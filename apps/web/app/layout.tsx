export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: "system-ui, sans-serif", margin: 20 }}>
        <h1>FFL Sim</h1>
        {children}
      </body>
    </html>
  );
}
