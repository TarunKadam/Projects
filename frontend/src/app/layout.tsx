"use client";
import Navbar from "@/components/Navbar/navbar";
import Footer from "@/components/Footer/footer";
// @ts-ignore
import "./globals.css";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <Navbar />
        <main>{children}</main>
        <Footer />
      </body>
    </html>
  );
}