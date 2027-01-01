"""Modbus register responses as returned by the pymodbus client."""

from collections.abc import Sequence

from pymodbus.pdu.data_message import PDUreadHoldingRegisters, PDUreadInputRegisters


class ReadHoldingRegistersResponse(PDUreadHoldingRegisters):
    """Response to reading holding registers."""

    registers: list[int]

    def __init__(self, registers: Sequence[int] | None = None) -> None:
        """Initialize response."""
        super().__init__(is_request=False, dev_id=1, registers=registers)


class ReadInputRegistersResponse(PDUreadInputRegisters):
    """Response to reading input registers."""

    registers: list[int]

    def __init__(self, registers: Sequence[int] | None = None) -> None:
        """Initialize response."""
        super().__init__(is_request=False, dev_id=1, registers=registers)
