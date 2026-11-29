using Microsoft.AspNetCore.Mvc;
using ProductsApi.Models;

namespace ProductsApi.Controllers;

// [ApiController] ativa a validação automática: Data Annotations inválidas
// geram 400 Bad Request (ProblemDetails) antes de entrar na action.
[ApiController]
[Route("api/[controller]")]
public class ProductsController : ControllerBase
{
    // Armazenamento em memória (suficiente para o exercício).
    // static + lock/Interlocked => seguro para requisições concorrentes.
    private static readonly List<Product> _products = new();
    private static readonly object _lock = new();
    private static int _nextId = 1;

    // POST api/products -> 201 Created + header Location
    [HttpPost]
    [ProducesResponseType(typeof(Product), StatusCodes.Status201Created)]
    [ProducesResponseType(StatusCodes.Status400BadRequest)]
    public ActionResult<Product> Create([FromBody] Product product)
    {
        lock (_lock)
        {
            product.Id = _nextId++;
            _products.Add(product);
        }
        return CreatedAtAction(nameof(GetById), new { id = product.Id }, product);
    }

    // GET api/products/{id} -> 200 OK ou 404 Not Found
    [HttpGet("{id:int}")]
    [ProducesResponseType(typeof(Product), StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public ActionResult<Product> GetById(int id)
    {
        Product? product;
        lock (_lock)
        {
            product = _products.FirstOrDefault(p => p.Id == id);
        }
        return product is null ? NotFound(new { message = $"Produto {id} não encontrado." }) : Ok(product);
    }

    // GET api/products -> 200 OK (lista, possivelmente vazia)
    [HttpGet]
    [ProducesResponseType(typeof(IEnumerable<Product>), StatusCodes.Status200OK)]
    public ActionResult<IEnumerable<Product>> GetAll()
    {
        lock (_lock)
        {
            return Ok(_products.ToList());
        }
    }
}
