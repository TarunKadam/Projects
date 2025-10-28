export default function Footer() {
  return (
    <footer
      style={{
        marginTop: "2rem",
        padding: "1rem",
        background: "#f1f1f1",
        textAlign: "center",
      }}
    >
      <p>© {new Date().getFullYear()} My Website. All rights reserved.</p>
    </footer>
  );
}