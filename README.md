# Flow-Heuristics

Optimization approach for distributing flow across parallel edges with volume-dependent transit times.  
Implementation and analysis conducted as part of my Bachelor's thesis in Mathematics at the University of Passau.


## Project Description

This project investigates a specific optimization problem from flow and network theory:

> **Goal:** Given a network with  two nodes and parallel edges between those nodes whose transit times increase linearly with the current volume, distribute the flow such that **the maximum possible amount arrives at the sink node within a fixed time horizon**.

In my [Bachelor's Thesis](bachelorthesis.pdf), three approaches are studied:

1. **Exact Solution**  
   For the case where the flow distribution is fixed at the start and cannot be changed afterwards, the problem can be formulated as a *Mixed-Integer Nonlinear Program (MINLP)*. Using the **BARON solver**, an exact solution can be obtained.

2. **Heuristic 1 – Static Distribution**  
   A heuristic that assigns flow once at the beginning and keeps the distribution constant.

3. **Heuristic 2 – Dynamic Routing (Main Implementation)**  
   Flow is redirected to the **currently fastest edge** at specific time steps.  
   The goal is to evaluate the efficiency of this strategy compared to the exact solution and the static heuristic.

The implementation serves both as a **practical realization** and as an **experimental study** of algorithmic behavior. The full thesis is included in the main directory.


## Technologies and Methods

- **Programming Language:** Python  
- **Optimization:** Mixed-Integer Nonlinear Programming (MINLP)  
- **Solver:** BARON  
- **Algorithm Development:** Custom heuristics implemented in Python
