function checkDisplay()
%CHECKDISPLAY Validate a freshly generated model without Python fixtures.
m = buildDisplay();
assert(numel(m.Rules)==4 && numel(m.Parameters)==8);
assert(isempty(m.Reactions) && isempty(m.Species));
[t,x,names] = sbiosimulate(m);
assert(isequal(names(:),{'gauge';'needle';'lampA';'lampB'}));
assert(t(1)==0 && abs(t(end)-1)<1e-12 && all(x(1,:)==0));
expected = [1-exp(-1), (1-exp(-0.5))^2, 1-exp(-1), 0];
assert(max(abs(x(end,:)-expected))<2e-7,'Unexpected unit step');
fprintf('Analytic step error %.10g\n',max(abs(x(end,:)-expected)));
end
