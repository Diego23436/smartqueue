import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import App from "../src/App";

describe("SmartQueue application", () => {
  it("renders the display page title", () => {
    render(
      <MemoryRouter initialEntries={["/display"]}>
        <App />
      </MemoryRouter>,
    );

    expect(
      screen.getByRole("heading", { name: "SmartQueue Display" }),
    ).toBeInTheDocument();
  });
});
