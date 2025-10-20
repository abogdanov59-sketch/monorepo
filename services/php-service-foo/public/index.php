<?php

declare(strict_types=1);

require __DIR__ . '/../vendor/autoload.php';

use App\Application;

$app = new Application();
$name = $_GET['name'] ?? 'World';

echo '<!DOCTYPE html><html><head><title>PHP Service Foo</title></head><body>';
echo '<div id="app">' . $app->greet($name) . '</div>';
echo '</body></html>';
