import { renderToStaticMarkup } from 'react-dom/server';
import { expect, it } from 'vitest';

import { api } from '../api';
import { Outcome } from './SidePanel';

it('distinguishes fragility improvements from risk-band changes after funding N042', async () => {
  const { delta } = await api.intervene([{ node_id: 'N042', amount_cr: 2.04 }]);
  const summary = renderToStaticMarkup(
    <Outcome
      delta={delta}
      fundedName="Sealsworks Rubber Industries"
      fundedAmount={2.04}
      anchorBefore={null}
      anchorAfter={null}
      anchorName={null}
      nodeById={new Map()}
      counterfactual={false}
      onToggleCounterfactual={() => {}}
    />,
  );

  expect(summary).toContain('Fragility fell for 8 companies and rose for none.');
  expect(summary).toContain('2 companies changed risk bands.');
});
