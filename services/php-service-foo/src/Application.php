<?php

declare(strict_types=1);

namespace App;

class Application
{
    public function greet(string $name): string
    {
        $sanitized = htmlspecialchars($name, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
        return sprintf('Hello %s', $sanitized);
    }
}
