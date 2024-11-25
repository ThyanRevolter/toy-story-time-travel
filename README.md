# Tri-County Water Lab

Woody's shared water-distribution analysis code for the Tri-County pump fleet.

Code lives in `src/`. Data and figures are regenerated from the simulator --
see `.gitignore`. Don't commit outputs; commit the code that makes them.

## Buzz's flexibility study

Run the shared simulator, then Buzz's analysis:

```bash
python src/simulate.py
python src/buzz_flexibility.py
```

Talk figure lands in `figures/buzz_flexibility.png`.
