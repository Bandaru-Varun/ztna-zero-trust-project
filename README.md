# Zero Trust Network Access (ZTNA) Project

Final Year Project – Computer Science  
Author: Varun Bandaru  
College: Hindu College of Engineering and Technology  

## Project Overview
This project implements a Zero Trust Network Access (ZTNA) security model where no user or device is trusted by default. Every request is verified using authentication, device trust validation, and policy-based access control before allowing access to internal services.

## Motivation
Traditional security systems trust users once they log in. If credentials are stolen, attackers can access internal systems easily. This project addresses that real-world security problem by enforcing continuous verification.

## How the System Works
- User authenticates and receives a JWT token
- All requests pass through a secure gateway
- Device trust is verified for every request
- Access policies are checked based on user role
- Internal services are never exposed directly

## Key Features
- Zero Trust architecture
- JWT-based authentication
- Device trust validation
- Policy-based authorization
- Gateway-protected internal services

## Real-World Relevance
Similar Zero Trust models are used by enterprises and cloud providers to replace traditional VPN-based access and improve security.
