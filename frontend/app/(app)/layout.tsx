import { AppSidebar } from "@/components/app-sidebar";
import { Navbar } from "@/components/navbar";

// Layout des pages de l'application : sidebar à gauche, navbar en haut
export default function AppLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="flex min-h-screen">
      <AppSidebar />
      <div className="flex flex-1 flex-col">
        <Navbar />
        <main className="flex-1 p-6">{children}</main>
      </div>
    </div>
  );
}
