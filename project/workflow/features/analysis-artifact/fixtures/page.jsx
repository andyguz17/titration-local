import { AnalysisPage, Select, Stat, StatRow, useCalculation } from "@helios/ui/page";
import { useState } from "react";

export default function Page() {
  const [label, setLabel] = useState("one");
  const totals = useCalculation("totals");
  const echo = useCalculation("echo", { label });
  const boom = useCalculation("boom");
  const missing = useCalculation("missing");
  return (
    <AnalysisPage title="VAL page" lede="A page made for a check.">
      <Select label="Label" options={["one", "two"]} value={label} onChange={setLabel} />
      <StatRow>
        <Stat label="Rows" data={totals} field="n" />
        <Stat label="Chosen" data={echo} field="label" />
        <Stat label="Broken" data={boom} field="n" />
        <Stat label="Absent" data={missing} field="n" />
      </StatRow>
    </AnalysisPage>
  );
}
