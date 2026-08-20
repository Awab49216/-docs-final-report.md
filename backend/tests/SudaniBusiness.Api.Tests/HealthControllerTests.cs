using Microsoft.AspNetCore.Mvc;
using SudaniBusiness.Api.Controllers;
using Xunit;

namespace SudaniBusiness.Api.Tests;

public class HealthControllerTests
{
    [Fact]
    public void Get_ReturnsOkWithHealthyStatus()
    {
        var controller = new HealthController();

        var result = Assert.IsType<OkObjectResult>(controller.Get());

        Assert.Equal(200, result.StatusCode);
    }
}
