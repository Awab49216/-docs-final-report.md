using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace SudaniBusiness.Api.Controllers;

// Demonstrates the Entra ID auth wiring end-to-end: any signed-in
// internal user can call /me, but /sales-only and /admin-only require
// the "SalesRep" / "PortalAdmin" Entra ID App Roles (docs/final-report.md
// Section 10). Stage 1 checks only these two roles.
[ApiController]
[Route("api/auth")]
[Authorize]
public class AuthController : ControllerBase
{
    [HttpGet("me")]
    public IActionResult Me()
    {
        var roles = User.FindAll(ClaimTypes.Role).Select(c => c.Value).ToArray();
        return Ok(new
        {
            name = User.Identity?.Name,
            roles,
        });
    }

    [HttpGet("sales-only")]
    [Authorize(Policy = "SalesRep")]
    public IActionResult SalesOnly() => Ok(new { message = "Sales Rep access confirmed." });

    [HttpGet("admin-only")]
    [Authorize(Policy = "PortalAdmin")]
    public IActionResult AdminOnly() => Ok(new { message = "Portal Admin access confirmed." });
}
