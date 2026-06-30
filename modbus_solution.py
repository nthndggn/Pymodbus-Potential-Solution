# 1. This import line is REMOVED from the top of the file:
# import pymodbus_mods  # noqa: F401   ← DELETE

# 2. Version constant is updated:
REQUIRED_PYMODBUS_VERSION = '3.13.1'   # was '3.8.0'

# 3. Two new methods added inside the class:

def _on_client_connect(self, connected: bool):
    if connected:
        logging.info("Client connected")
    else:
        logging.info("Client disconnected")

def _on_pdu(self, is_request, pdu):
    if is_request:
        now = time.time()
        for client in self.server.active_connections.values():
            client.last_activity_timestamp = now
    return pdu

# 4. Two new parameters added to the server constructor:
self.server = pmbs.ModbusTcpServer(
    context=self.context,
    framer=FramerType.SOCKET,
    identity=self.identity,
    address=("0.0.0.0", env_port),
    trace_connect=self._on_client_connect,   # ← NEW
    trace_pdu=self._on_pdu,                  # ← NEW
)
