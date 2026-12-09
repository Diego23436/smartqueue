"""office-service application factory."""

import os

import click
from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException
from werkzeug.security import generate_password_hash

from . import models  # Register models for Flask-Migrate.
from .config import Config
from .extensions import db, migrate
from .routes import bp


def create_app(config=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config)

    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp)

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        code = error.name.lower().replace(" ", "_")
        response = jsonify({"error": code, "message": error.description})
        return response, error.code

    @app.cli.command("create-admin")
    def create_admin():
        """Create the initial admin from ADMIN_EMAIL and ADMIN_PASSWORD."""
        email = os.environ.get("ADMIN_EMAIL", "").strip().lower()
        password = os.environ.get("ADMIN_PASSWORD", "")
        if not email or not password:
            raise click.ClickException(
                "Set ADMIN_EMAIL and ADMIN_PASSWORD before running this command."
            )

        existing = models.User.query.filter_by(email=email).first()
        if existing:
            click.echo(f"Admin account already exists: {email}")
            return

        user = models.User(
            full_name="Administrator",
            email=email,
            password_hash=generate_password_hash(password),
            role="ADMIN",
        )
        db.session.add(user)
        db.session.commit()
        click.echo(f"Created admin account: {email}")

    @app.cli.command("seed-demo")
    def seed_demo():
        """Create sample services, counters, and agent accounts idempotently."""
        service_specs = [
            ("Consultation", "C"),
            ("Pharmacy", "P"),
            ("Laboratory", "L"),
            ("Cashier", "K"),
        ]
        services = {}
        for name, prefix in service_specs:
            service = models.Service.query.filter_by(name=name).first()
            if service is None:
                service = models.Service(name=name, prefix=prefix)
                db.session.add(service)
            elif service.prefix != prefix:
                raise click.ClickException(
                    f"Demo service {name} exists with unexpected prefix {service.prefix}."
                )
            services[name] = service
        db.session.commit()

        counter_specs = [
            ("Counter 1", "Consultation"),
            ("Counter 2", "Consultation"),
            ("Counter 3", "Pharmacy"),
            ("Counter 4", "Laboratory"),
            ("Counter 5", "Cashier"),
        ]
        for name, service_name in counter_specs:
            existing = models.Counter.query.filter_by(
                name=name, service_id=services[service_name].id
            ).first()
            if existing is None:
                db.session.add(models.Counter(name=name, service=services[service_name]))

        demo_password = os.environ.get("DEMO_AGENT_PASSWORD", "agent123")
        agent_specs = [
            ("Demo Agent One", "agent1@smartqueue.local"),
            ("Demo Agent Two", "agent2@smartqueue.local"),
        ]
        for full_name, email in agent_specs:
            existing = models.User.query.filter_by(email=email).first()
            if existing is None:
                db.session.add(
                    models.User(
                        full_name=full_name,
                        email=email,
                        password_hash=generate_password_hash(demo_password),
                        role="AGENT",
                    )
                )

        db.session.commit()
        click.echo("Demo data is ready (4 services, 5 counters, 2 agents).")

    return app
