import Link from "next/link";

export default function Navbar() {
  return (
    <nav style={{ padding: "1rem", background: "#eee" }}>
      <Link href="/">Home</Link> |{" "}
      <Link href="/events">Events</Link> |{" "}
      <Link href="/sponsors">Sponsors</Link> |{" "}
      <Link href="/team">Team</Link>

    </nav>
  );
}