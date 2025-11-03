import unittest
import math
from calc import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()
        # 禁用GUI显示
        self.calc.window.withdraw()
    
    def test_basic_addition(self):
        """测试基本加法运算"""
        self.calc.add_to_expression(2)
        self.calc.append_operator('+')
        self.calc.add_to_expression(3)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, '5.0')
    
    def test_basic_subtraction(self):
        """测试基本减法运算"""
        self.calc.add_to_expression(5)
        self.calc.append_operator('-')
        self.calc.add_to_expression(2)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, '3.0')
    
    def test_basic_multiplication(self):
        """测试基本乘法运算"""
        self.calc.add_to_expression(4)
        self.calc.append_operator('*')
        self.calc.add_to_expression(3)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, '12.0')
    
    def test_basic_division(self):
        """测试基本除法运算"""
        self.calc.add_to_expression(10)
        self.calc.append_operator('/')
        self.calc.add_to_expression(2)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, '5.0')
    
    def test_square(self):
        """测试平方功能"""
        self.calc.add_to_expression(5)
        self.calc.square()
        self.assertEqual(self.calc.current_expression, '25.0')
    
    def test_square_root(self):
        """测试平方根功能"""
        self.calc.add_to_expression(16)
        self.calc.sqrt()
        self.assertEqual(self.calc.current_expression, '4.0')
    
    def test_cube(self):
        """测试立方功能"""
        self.calc.add_to_expression(3)
        self.calc.cube()
        self.assertEqual(self.calc.current_expression, '27.0')
    
    def test_power(self):
        """测试幂运算功能"""
        self.calc.add_to_expression(2)
        self.calc.power()
        self.calc.add_to_expression(3)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, '8.0')
    
    def test_natural_logarithm(self):
        """测试自然对数功能"""
        self.calc.add_to_expression(math.e)
        self.calc.ln()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_common_logarithm(self):
        """测试常用对数功能"""
        self.calc.add_to_expression(100)
        self.calc.log10()
        self.assertEqual(self.calc.current_expression, '2.0')
    
    def test_sine_degrees(self):
        """测试正弦函数（度模式）"""
        self.calc.add_to_expression(90)
        self.calc.sin()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_sine_radians(self):
        """测试正弦函数（弧度模式）"""
        self.calc.radians_mode()
        self.calc.add_to_expression(math.pi/2)
        self.calc.sin()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_cosine_degrees(self):
        """测试余弦函数（度模式）"""
        self.calc.add_to_expression(0)
        self.calc.cos()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_cosine_radians(self):
        """测试余弦函数（弧度模式）"""
        self.calc.radians_mode()
        self.calc.add_to_expression(0)
        self.calc.cos()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_tangent_degrees(self):
        """测试正切函数（度模式）"""
        self.calc.add_to_expression(45)
        self.calc.tan()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_tangent_radians(self):
        """测试正切函数（弧度模式）"""
        self.calc.radians_mode()
        self.calc.add_to_expression(math.pi/4)
        self.calc.tan()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_hyperbolic_sine(self):
        """测试双曲正弦函数"""
        self.calc.add_to_expression(0)
        self.calc.sinh()
        self.assertAlmostEqual(float(self.calc.current_expression), 0.0, places=10)
    
    def test_hyperbolic_cosine(self):
        """测试双曲余弦函数"""
        self.calc.add_to_expression(0)
        self.calc.cosh()
        self.assertAlmostEqual(float(self.calc.current_expression), 1.0, places=10)
    
    def test_hyperbolic_tangent(self):
        """测试双曲正切函数"""
        self.calc.add_to_expression(0)
        self.calc.tanh()
        self.assertAlmostEqual(float(self.calc.current_expression), 0.0, places=10)
    
    def test_factorial(self):
        """测试阶乘功能"""
        self.calc.add_to_expression(5)
        self.calc.factorial()
        self.assertEqual(self.calc.current_expression, '120')
    
    def test_pi_constant(self):
        """测试π常数"""
        # 模拟点击π按钮
        self.calc.add_to_expression(math.pi)
        self.assertAlmostEqual(float(self.calc.current_expression), math.pi, places=10)
    
    def test_e_constant(self):
        """测试e常数"""
        # 模拟点击e按钮
        self.calc.add_to_expression(math.e)
        self.assertAlmostEqual(float(self.calc.current_expression), math.e, places=10)
    
    def test_clear_function(self):
        """测试清除功能"""
        self.calc.add_to_expression(123)
        self.calc.clear()
        self.assertEqual(self.calc.current_expression, '')
        self.assertEqual(self.calc.total_expression, '')
    
    def test_division_by_zero(self):
        """测试除以零错误处理"""
        self.calc.add_to_expression(10)
        self.calc.append_operator('/')
        self.calc.add_to_expression(0)
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, 'Error')
    
    def test_invalid_input(self):
        """测试无效输入错误处理"""
        # 尝试计算无效表达式
        self.calc.current_expression = 'invalid'
        self.calc.evaluate()
        self.assertEqual(self.calc.current_expression, 'Error')

if __name__ == '__main__':
    unittest.main()