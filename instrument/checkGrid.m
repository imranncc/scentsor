function checkGrid(rows)
if nargin==0
    rows = runGrid();
end
assert(height(rows)==720 && all(isfinite(rows{:,2:end}),'all'));
a = rows(rows.setting==3,:);
b = rows(rows.setting==7,:);
assert(isequal(a.time,b.time));
hidden = max(abs(a.gauge-b.gauge));
visible = max(abs(a.screen-b.screen));
assert(hidden>0.5 && visible<2e-7);
assert(all(rows.time(rows.segment==11)==8));
fprintf('Swap difference gauge %.9f screen %.10g\n',hidden,visible);
end
