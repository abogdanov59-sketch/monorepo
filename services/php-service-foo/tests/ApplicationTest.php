<?php

declare(strict_types=1);

use App\Application;
use PHPUnit\Framework\TestCase;

final class ApplicationTest extends TestCase
{
    public function testGreetEscapesInput(): void
    {
        $app = new Application();
        $this->assertSame('Hello &lt;script&gt;', $app->greet('<script>'));
    }
}
