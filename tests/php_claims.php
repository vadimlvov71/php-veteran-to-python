<?php

// Executable proof of the PHP behaviour the docs contrast Python with.
// Run: php tests/php_claims.php (exit code 1 on any failure).

$failed = false;

function check(string $claim, bool $ok): void
{
    global $failed;
    echo ($ok ? 'ok    ' : 'FAIL  ') . $claim . PHP_EOL;
    if (!$ok) {
        $failed = true;
    }
}

check('"0" is falsy', !"0");
check('"0.0" is truthy', (bool) "0.0");
check('"10" == "1e1" (numeric strings compare as numbers)', "10" == "1e1");
check('intdiv(-7, 2) === -3', intdiv(-7, 2) === -3);
check('-7 % 3 === -1', -7 % 3 === -1);
check('round(2.5) == 3', round(2.5) == 3.0);
check('(int) "12abc" === 12', (int) "12abc" === 12);
check('"5" + 3 === 8', "5" + 3 === 8);
check('keys "1" and 1 collide', count(["1" => 'a', 1 => 'b']) === 1);

$a = [1];
$b = $a;
$b[] = 2;
check('array assignment copies', $a === [1]);

$x = 1;
$byValue = function () use ($x) { return $x; };
$arrow = fn () => $x;
$x = 2;
check('use ($x) captures the value', $byValue() === 1);
check('arrow function captures the value', $arrow() === 1);

$s = 'abc';
$s[0] = 'X';
check('strings are mutable by offset', $s === 'Xbc');

$items = [0, 0, 5];
foreach ($items as $key => $value) {
    if ($value === 0) {
        unset($items[$key]);
    }
}
check('foreach iterates over a copy', array_values($items) === [5]);

$counter = 1;
function readGlobal(): bool
{
    return isset($counter);
}
check('globals are invisible inside functions', readGlobal() === false);

exit($failed ? 1 : 0);
