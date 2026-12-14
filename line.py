from abc import ABC, abstractmethod

class LineStrategy(ABC):
    @abstractmethod
    def draw_line(self, raster, x0, y0, x1, y1):
        pass

    def _implicit_line_equation(self, x0, y0, x1, y1, x, y):
        # evaluates implict equation of line defined by params as (x,y)
        return (y0-y1)*x + (x1-x0)*y + x0*y1 - x1*y0

class PositiveSmallSlopeLine(LineStrategy):
    # m > 0 and in (0, 1])
    def draw_line(self, raster, x0, y0, x1, y1):
        y = y0

        for x in range(x0, x1+1):
            raster.set_pixel(x, y, (255,255,255))

            f_x_y = self._implicit_line_equation(x0, y0, x1, y1, x+1, y+0.5)

            if f_x_y < 0:
                y = y + 1

class NegativeSmallSlopeLine(LineStrategy):
    # m < 0 and in (-1, 0]
    def draw_line(self, raster, x0, y0, x1, y1):
        y = y0

        for x in range(x0, x1+1):
            raster.set_pixel(x, y, (255,255,255))

            f_x_y = self._implicit_line_equation(x0, y0, x1, y1, x+1, y-0.5)

            if f_x_y > 0:
                y = y - 1

class PositiveLargeSlopeLine(LineStrategy):
    def draw_line(self, raster, x0, y0, x1, y1):
        x = x0

        for y in range(y0, y1+1):
            raster.set_pixel(x, y, (255,255,255))

            f_x_y = self._implicit_line_equation(x0, y0, x1, y1, x+0.5, y+1)

            if f_x_y > 0:
                x = x + 1

class NegativeLargeSlopeLine(LineStrategy):
    def draw_line(self, raster, x0, y0, x1, y1):
        x = x0

        for y in range(y0, y1-1, -1):
            raster.set_pixel(x, y, (255,255,255))

            f_x_y = self._implicit_line_equation(x0, y0, x1, y1, x+0.5, y-1)

            if f_x_y < 0:
                x = x + 1

class VerticalLine(LineStrategy):
    def draw_line(self, raster, x0, y0, x1, y1):
        if y0 > y1:
            temp = y0
            y0 = y1
            y1 = temp

        for y in range(y0, y1+1):
            raster.set_pixel(x0, y, (255,255,255))