function summary = checkPeak()
%CHECKPEAK A one-tick command can peak between the recorded endpoints.
model = buildDisplay();
rates = [1 4 20];
summary = zeros(numel(rates),3);
for i = 1:numel(rates)
    n = rates(i);
    cmd = zeros(3*n,2);
    cmd(1:n,1) = 1;
    s = runDisplay(model,cmd,[1 1],1/n);
    [peak,j] = max(s(:,2));
    summary(i,:) = [n,j/n,peak];
    if i==1
        whole = s;
    else
        assert(max(abs(whole-s(n:n:end,:)),[],'all')<2e-7);
    end
end
% For the equal-lag pulse, set the difference of two step derivatives to zero.
exactTime = 1 + 1/(exp(1)-1);
assert(abs(summary(3,2)-exactTime)<0.025);
assert(summary(3,3)-summary(1,3)>0.015);
fprintf('Samples per tick | peak time | peak level\n');
fprintf('%d %.3f %.9f\n',summary');
end
