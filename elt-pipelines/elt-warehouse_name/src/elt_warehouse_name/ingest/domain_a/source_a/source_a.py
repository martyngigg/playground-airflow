import pyarrow as pa


class Extract:
    def extract(self) -> pa.Table:
        return pa.table({"id": pa.array([1, 2, 3], pa.int8())})
