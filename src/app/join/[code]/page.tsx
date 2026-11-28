import { Suspense } from "react";
import { JoinController } from "@/components/join-controller";

export default function JoinTablePage({
  params,
}: {
  params: Promise<{ code: string }>;
}) {
  return (
    <Suspense fallback={null}>
      <JoinTable params={params} />
    </Suspense>
  );
}

async function JoinTable({ params }: { params: Promise<{ code: string }> }) {
  const { code } = await params;
  return <JoinController code={code} />;
}
