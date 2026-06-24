import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'Rad-AI • Medical AI Assistant',
  description: 'AI-powered radiology assistant',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}