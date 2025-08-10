def get_backend(name: str):
    # "aer" por defecto; IBM opcional si paquete está instalado y credenciales disponibles
    if name == "aer":
        from qiskit_aer import AerSimulator
        return AerSimulator()
    if name.startswith("ibm"):
        try:
            from qiskit_ibm_runtime import QiskitRuntimeService
            svc = QiskitRuntimeService()
            return svc.backend(name)
        except Exception:
            # Fallback
            from qiskit_aer import AerSimulator
            return AerSimulator()
    # fallback
    from qiskit_aer import AerSimulator
    return AerSimulator()
