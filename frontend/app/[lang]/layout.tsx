// Owner: FE
import type { ReactNode } from "react";

export default function LangLayout({
  children,
}: {
  children: ReactNode;
  params: Promise<{ lang: string }>;
}) {
  return <>{children}</>;
}
