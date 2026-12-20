% MATLAB / Octave Basics


% Clear workspace and command window
clc;
clear;

% Variables
x = 5;
y = 10;

z = x + y;

fprintf('The answer is: %d\n', z);

% Create vectors
rowVec = [1 2 3];
colVec = [1; 2; 3];

disp('Row vector:');
disp(rowVec);

disp('Column vector:');
disp(colVec);

% Create matrix
A = [1 2 3;
     4 5 6;
     7 8 9];

disp('My matrix:');
disp(A);
disp('Matrix with rows and cols flipped');
disp(A');

% Matrix multiplication

B = [1 2; 3 4];
C = [5 6; 7 8];
disp('Matrix multiplication:');
disp(B * C);

% Plotting 

% Create x values starting at 0, increasing by 0.1, until approximately 2π
x = 0:0.1:2*pi;

figure(1);
plot(x, sin(x));
xlabel('X Values');
ylabel('Sine Values');
title('Sine Wave');
% Control axis boundaries
axis([0 2*pi -1 1]);
print('sine_wave.png', '-dpng');

% Plot sine and cosine together

figure(2);

plot(x, sin(x), 'b');
hold on;

plot(x, cos(x), 'r');

xlabel('X values');
ylabel('Y values');
title('Sine and Cosine Waves');

legend('Sine', 'Cosine');

hold off;

print('two_waves.png', '-dpng');

% For loops
for i = 1:5
    disp(i);
end

% LENGTH AND SIZE

myVector = [2 4 6 8 10];

N = length(myVector);

myMatrix = [1 2 3; 4 5 6];

[rowCount, columnCount] = size(myMatrix);

fprintf('Vector length: %d\n', N);
fprintf('Rows: %d\n', rowCount);
fprintf('Columns: %d\n', columnCount);

% SUBPLOTS

x = 0:0.1:2*pi;

figure(3);

% three rows, one column, position
subplot(3,1,1);
plot(x,sin(x));
title('Sine Wave');

subplot(3,1,2);
plot(x,cos(x));
title('Cosine Wave');

subplot(3,1,3);
plot(x,sin(x).*cos(x));
title('Sine multiplied by cosine');

print('subplots.png','-dpng');

% Create a function

function fibNum = fibonacci(n)

    if n <= 1
        fibNum = n;
    else
        fibNum = fibonacci(n-1) + fibonacci(n-2);
    end

end
recursionDepth = 10;

fibNum = fibonacci(recursionDepth);

fprintf('Fibonacci(%d) = %d\n', ...
        recursionDepth, fibNum);



