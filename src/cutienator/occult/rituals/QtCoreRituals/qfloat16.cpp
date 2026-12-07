//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfloat16.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 4. Kept as it is when the
//  generator runs again. Edited by hand on 2026-12-07, at the end of the
//  file: ritual_cute_qfloat16_to_float, for qfloat16.__float__.
#include <QtCore/qmetatype.h>
#include <QtCore/qfloat16.h>

//  qfloat16::qfloat16(Qt::Initialization a0)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16C1EN2Qt14InitializationE(Qt::Initialization a0) {
  return new qfloat16(a0);
}

#if !(QFLOAT16_IS_NATIVE)
//  qfloat16::qfloat16()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16C1Ev() {
  return new qfloat16();
}
#endif  // !(QFLOAT16_IS_NATIVE)

#if !(QFLOAT16_IS_NATIVE)
//  qfloat16::qfloat16(float f)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16C1Ef(float f) {
  return new qfloat16(f);
}
#endif  // !(QFLOAT16_IS_NATIVE)

#if !(QFLOAT16_IS_NATIVE)
//  float qfloat16::operator float() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK8qfloat16cvfEv(const qfloat16 *self) {
  return self->operator float();
}
#endif  // !(QFLOAT16_IS_NATIVE)

//  bool qfloat16::isInf() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8qfloat165isInfEv(const qfloat16 *self) {
  return self->isInf();
}

//  bool qfloat16::isNaN() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8qfloat165isNaNEv(const qfloat16 *self) {
  return self->isNaN();
}

//  bool qfloat16::isFinite() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8qfloat168isFiniteEv(const qfloat16 *self) {
  return self->isFinite();
}

//  int qfloat16::fpClassify() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK8qfloat1610fpClassifyEv(const qfloat16 *self) {
  return self->fpClassify();
}

//  qfloat16 qfloat16::copySign(qfloat16 sign) const
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZNK8qfloat168copySignES_(
    const qfloat16 *self,
    const qfloat16 *sign) {
  return new qfloat16(self->copySign(*sign));
}

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_epsilon()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1614_limit_epsilonEv() {
  return new qfloat16(qfloat16::_limit_epsilon());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_min()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1610_limit_minEv() {
  return new qfloat16(qfloat16::_limit_min());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_denorm_min()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1617_limit_denorm_minEv() {
  return new qfloat16(qfloat16::_limit_denorm_min());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_max()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1610_limit_maxEv() {
  return new qfloat16(qfloat16::_limit_max());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_lowest()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1613_limit_lowestEv() {
  return new qfloat16(qfloat16::_limit_lowest());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_infinity()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1615_limit_infinityEv() {
  return new qfloat16(qfloat16::_limit_infinity());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
//  qfloat16 qfloat16::_limit_quiet_NaN()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1616_limit_quiet_NaNEv() {
  return new qfloat16(qfloat16::_limit_quiet_NaN());
}
#endif  // !(defined(__STDCPP_FLOAT16_T__))

#if !(defined(__STDCPP_FLOAT16_T__))
#if QT_CONFIG(signaling_nan)
//  qfloat16 qfloat16::_limit_signaling_NaN()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat1620_limit_signaling_NaNEv() {
  return new qfloat16(qfloat16::_limit_signaling_NaN());
}
#endif  // QT_CONFIG(signaling_nan)
#endif  // !(defined(__STDCPP_FLOAT16_T__))

//  bool qfloat16::isNormal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8qfloat168isNormalEv(const qfloat16 *self) {
  return self->isNormal();
}

//  qfloat16 qfloat16::operator++(int a0)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16ppEi(qfloat16 *self, int a0) {
  return new qfloat16(self->operator++(a0));
}

//  qfloat16 &qfloat16::operator++()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16ppEv(qfloat16 *self) {
  return &(self->operator++());
}

//  qfloat16 qfloat16::operator--(int a0)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16mmEi(qfloat16 *self, int a0) {
  return new qfloat16(self->operator--(a0));
}

//  qfloat16 &qfloat16::operator--()
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16mmEv(qfloat16 *self) {
  return &(self->operator--());
}

//  qfloat16::qfloat16(Wrap nibble)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16C1ENS_4WrapE(const qfloat16::Wrap *nibble) {
  return new qfloat16(*nibble);
}

//  qfloat16 operator+(qfloat16 a)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zps8qfloat16(const qfloat16 *a) {
  return new qfloat16(operator+(*a));
}

//  qfloat16 operator-(qfloat16 a)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zng8qfloat16(const qfloat16 *a) {
  return new qfloat16(operator-(*a));
}

//  qfloat16 operator+(qfloat16 a, qfloat16 b)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zpl8qfloat16S_(const qfloat16 *a, const qfloat16 *b) {
  return new qfloat16(operator+(*a, *b));
}

//  qfloat16 operator-(qfloat16 a, qfloat16 b)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zmi8qfloat16S_(const qfloat16 *a, const qfloat16 *b) {
  return new qfloat16(operator-(*a, *b));
}

//  qfloat16 operator*(qfloat16 a, qfloat16 b)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zml8qfloat16S_(const qfloat16 *a, const qfloat16 *b) {
  return new qfloat16(operator*(*a, *b));
}

//  qfloat16 operator/(qfloat16 a, qfloat16 b)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_Zdv8qfloat16S_(const qfloat16 *a, const qfloat16 *b) {
  return new qfloat16(operator/(*a, *b));
}

//  long double operator+(qfloat16 lhs, long double rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zpl8qfloat16e(
    const qfloat16 *lhs,
    const long double *rhs) {
  return new long double(operator+(*lhs, *rhs));
}

//  long double operator+(long double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zple8qfloat16(
    const long double *lhs,
    const qfloat16 *rhs) {
  return new long double(operator+(*lhs, *rhs));
}

//  long double operator-(qfloat16 lhs, long double rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zmi8qfloat16e(
    const qfloat16 *lhs,
    const long double *rhs) {
  return new long double(operator-(*lhs, *rhs));
}

//  long double operator-(long double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zmie8qfloat16(
    const long double *lhs,
    const qfloat16 *rhs) {
  return new long double(operator-(*lhs, *rhs));
}

//  long double operator*(qfloat16 lhs, long double rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zml8qfloat16e(
    const qfloat16 *lhs,
    const long double *rhs) {
  return new long double(operator*(*lhs, *rhs));
}

//  long double operator*(long double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zmle8qfloat16(
    const long double *lhs,
    const qfloat16 *rhs) {
  return new long double(operator*(*lhs, *rhs));
}

//  long double operator/(qfloat16 lhs, long double rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zdv8qfloat16e(
    const qfloat16 *lhs,
    const long double *rhs) {
  return new long double(operator/(*lhs, *rhs));
}

//  long double operator/(long double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
long double *ritual_Zdve8qfloat16(
    const long double *lhs,
    const qfloat16 *rhs) {
  return new long double(operator/(*lhs, *rhs));
}

//  qfloat16 &operator+=(qfloat16 &lhs, long double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZpLR8qfloat16e(qfloat16 *lhs, const long double *rhs) {
  return &(operator+=(*lhs, *rhs));
}

//  qfloat16 &operator-=(qfloat16 &lhs, long double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmIR8qfloat16e(qfloat16 *lhs, const long double *rhs) {
  return &(operator-=(*lhs, *rhs));
}

//  qfloat16 &operator*=(qfloat16 &lhs, long double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmLR8qfloat16e(qfloat16 *lhs, const long double *rhs) {
  return &(operator*=(*lhs, *rhs));
}

//  qfloat16 &operator/=(qfloat16 &lhs, long double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZdVR8qfloat16e(qfloat16 *lhs, const long double *rhs) {
  return &(operator/=(*lhs, *rhs));
}

//  double operator+(qfloat16 lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zpl8qfloat16d(const qfloat16 *lhs, double rhs) {
  return operator+(*lhs, rhs);
}

//  double operator+(double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zpld8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator+(lhs, *rhs);
}

//  double operator-(qfloat16 lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmi8qfloat16d(const qfloat16 *lhs, double rhs) {
  return operator-(*lhs, rhs);
}

//  double operator-(double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmid8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator-(lhs, *rhs);
}

//  double operator*(qfloat16 lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zml8qfloat16d(const qfloat16 *lhs, double rhs) {
  return operator*(*lhs, rhs);
}

//  double operator*(double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmld8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator*(lhs, *rhs);
}

//  double operator/(qfloat16 lhs, double rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zdv8qfloat16d(const qfloat16 *lhs, double rhs) {
  return operator/(*lhs, rhs);
}

//  double operator/(double lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zdvd8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator/(lhs, *rhs);
}

//  qfloat16 &operator+=(qfloat16 &lhs, double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZpLR8qfloat16d(qfloat16 *lhs, double rhs) {
  return &(operator+=(*lhs, rhs));
}

//  qfloat16 &operator-=(qfloat16 &lhs, double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmIR8qfloat16d(qfloat16 *lhs, double rhs) {
  return &(operator-=(*lhs, rhs));
}

//  qfloat16 &operator*=(qfloat16 &lhs, double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmLR8qfloat16d(qfloat16 *lhs, double rhs) {
  return &(operator*=(*lhs, rhs));
}

//  qfloat16 &operator/=(qfloat16 &lhs, double rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZdVR8qfloat16d(qfloat16 *lhs, double rhs) {
  return &(operator/=(*lhs, rhs));
}

//  float operator+(qfloat16 lhs, float rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zpl8qfloat16f(const qfloat16 *lhs, float rhs) {
  return operator+(*lhs, rhs);
}

//  float operator+(float lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zplf8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator+(lhs, *rhs);
}

//  float operator-(qfloat16 lhs, float rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zmi8qfloat16f(const qfloat16 *lhs, float rhs) {
  return operator-(*lhs, rhs);
}

//  float operator-(float lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zmif8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator-(lhs, *rhs);
}

//  float operator*(qfloat16 lhs, float rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zml8qfloat16f(const qfloat16 *lhs, float rhs) {
  return operator*(*lhs, rhs);
}

//  float operator*(float lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zmlf8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator*(lhs, *rhs);
}

//  float operator/(qfloat16 lhs, float rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zdv8qfloat16f(const qfloat16 *lhs, float rhs) {
  return operator/(*lhs, rhs);
}

//  float operator/(float lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
float ritual_Zdvf8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator/(lhs, *rhs);
}

//  qfloat16 &operator+=(qfloat16 &lhs, float rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZpLR8qfloat16f(qfloat16 *lhs, float rhs) {
  return &(operator+=(*lhs, rhs));
}

//  qfloat16 &operator-=(qfloat16 &lhs, float rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmIR8qfloat16f(qfloat16 *lhs, float rhs) {
  return &(operator-=(*lhs, rhs));
}

//  qfloat16 &operator*=(qfloat16 &lhs, float rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZmLR8qfloat16f(qfloat16 *lhs, float rhs) {
  return &(operator*=(*lhs, rhs));
}

//  qfloat16 &operator/=(qfloat16 &lhs, float rhs)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZdVR8qfloat16f(qfloat16 *lhs, float rhs) {
  return &(operator/=(*lhs, rhs));
}

//  double operator+(qfloat16 lhs, int rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zpl8qfloat16i(const qfloat16 *lhs, int rhs) {
  return operator+(*lhs, rhs);
}

//  double operator+(int lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zpli8qfloat16(int lhs, const qfloat16 *rhs) {
  return operator+(lhs, *rhs);
}

//  double operator-(qfloat16 lhs, int rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmi8qfloat16i(const qfloat16 *lhs, int rhs) {
  return operator-(*lhs, rhs);
}

//  double operator-(int lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmii8qfloat16(int lhs, const qfloat16 *rhs) {
  return operator-(lhs, *rhs);
}

//  double operator*(qfloat16 lhs, int rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zml8qfloat16i(const qfloat16 *lhs, int rhs) {
  return operator*(*lhs, rhs);
}

//  double operator*(int lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zmli8qfloat16(int lhs, const qfloat16 *rhs) {
  return operator*(lhs, *rhs);
}

//  double operator/(qfloat16 lhs, int rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zdv8qfloat16i(const qfloat16 *lhs, int rhs) {
  return operator/(*lhs, rhs);
}

//  double operator/(int lhs, qfloat16 rhs)
extern "C" Q_DECL_EXPORT
double ritual_Zdvi8qfloat16(int lhs, const qfloat16 *rhs) {
  return operator/(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const qfloat16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16S1_(const qfloat16 *lhs, const qfloat16 *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const qfloat16 &lhs, const long double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKe(const qfloat16 *lhs, const long double *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator!=(*lhs, *rhs);
}

//  bool operator<(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator<(*lhs, *rhs);
}

//  bool operator>(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator>(*lhs, *rhs);
}

//  bool operator<=(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator<=(*lhs, *rhs);
}

//  bool operator>=(const long double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKeRK8qfloat16(const long double *lhs, const qfloat16 *rhs) {
  return operator>=(*lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const double &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKd(const qfloat16 *lhs, double rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const double &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKdRK8qfloat16(double lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const float &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKf(const qfloat16 *lhs, float rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const float &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKfRK8qfloat16(float lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const qint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKa(const qfloat16 *lhs, qint8 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const qint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKaRK8qfloat16(qint8 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const quint8 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKh(const qfloat16 *lhs, quint8 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const quint8 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKhRK8qfloat16(quint8 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const qint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKs(const qfloat16 *lhs, qint16 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const qint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKsRK8qfloat16(qint16 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const quint16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKt(const qfloat16 *lhs, quint16 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const quint16 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKtRK8qfloat16(quint16 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const qint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKi(const qfloat16 *lhs, qint32 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const qint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKiRK8qfloat16(qint32 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const quint32 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKj(const qfloat16 *lhs, quint32 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const quint32 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKjRK8qfloat16(quint32 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKl(const qfloat16 *lhs, long rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKlRK8qfloat16(long lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const unsigned long &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKm(const qfloat16 *lhs, unsigned long rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const unsigned long &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKmRK8qfloat16(unsigned long lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const qint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKx(const qfloat16 *lhs, qint64 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const qint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKxRK8qfloat16(qint64 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

//  bool operator==(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator==(*lhs, rhs);
}

//  bool operator!=(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator!=(*lhs, rhs);
}

//  bool operator<(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator<(*lhs, rhs);
}

//  bool operator>(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator>(*lhs, rhs);
}

//  bool operator<=(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator<=(*lhs, rhs);
}

//  bool operator>=(const qfloat16 &lhs, const quint64 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKy(const qfloat16 *lhs, quint64 rhs) {
  return operator>=(*lhs, rhs);
}

//  bool operator==(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator==(lhs, *rhs);
}

//  bool operator!=(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator!=(lhs, *rhs);
}

//  bool operator<(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator<(lhs, *rhs);
}

//  bool operator>(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator>(lhs, *rhs);
}

//  bool operator<=(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator<=(lhs, *rhs);
}

//  bool operator>=(const quint64 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKyRK8qfloat16(quint64 lhs, const qfloat16 *rhs) {
  return operator>=(lhs, *rhs);
}

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator<<(QDataStream &ds, qfloat16 f)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStream8qfloat16(
    QDataStream *ds,
    const qfloat16 *f) {
  return &(operator<<(*ds, *f));
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  QDataStream &operator>>(QDataStream &ds, qfloat16 &f)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR8qfloat16(
    QDataStream *ds,
    qfloat16 *f) {
  return &(operator>>(*ds, *f));
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QTextStream &operator<<(QTextStream &ts, qfloat16 f)
extern "C" Q_DECL_EXPORT
QTextStream *ritual_ZlsR11QTextStream8qfloat16(
    QTextStream *ts,
    const qfloat16 *f) {
  return &(operator<<(*ts, *f));
}

//  QTextStream &operator>>(QTextStream &ts, qfloat16 &f)
extern "C" Q_DECL_EXPORT
QTextStream *ritual_ZrsR11QTextStreamR8qfloat16(
    QTextStream *ts,
    qfloat16 *f) {
  return &(operator>>(*ts, *f));
}

//  qfloat16::~qfloat16()
extern "C" Q_DECL_EXPORT
void ritual_ZN8qfloat16D1Ev(qfloat16 *self) {
  delete self;
}

//  a long double a ritual of qfloat16 gave
extern "C" Q_DECL_EXPORT
void ritual_drop_qfloat16__long_double(long double *self) {
  delete self;
}

//  qfloat16::qfloat16<int, void>(int value)
extern "C" Q_DECL_EXPORT
qfloat16 * ritual_ZN8qfloat16C2IivEET_(
    int value) {
  return new qfloat16(value);
}

//  qfloat16::qfloat16<double, void>(double value)
extern "C" Q_DECL_EXPORT
qfloat16 * ritual_ZN8qfloat16C2IdvEET_(
    double value) {
  return new qfloat16(value);
}

//  qfloat16::qfloat16<bool, void>(bool value)
extern "C" Q_DECL_EXPORT
qfloat16 * ritual_ZN8qfloat16C2IbvEET_(
    bool value) {
  return new qfloat16(value);
}

//  qfloat16::qfloat16<long long, void>(long long value)
extern "C" Q_DECL_EXPORT
qfloat16 * ritual_ZN8qfloat16C2IxvEET_(
    long long value) {
  return new qfloat16(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qfloat16::qfloat16(const qfloat16 &other)
extern "C" Q_DECL_EXPORT
qfloat16 *ritual_ZN8qfloat16C1ERKS_(const qfloat16 *other) {
  return new qfloat16(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if defined(QT_SUPPORTS_INT128)
//  bool operator==(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator!=(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<=(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>=(const qfloat16 &lhs, const qint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKn(const qfloat16 *lhs, const qint128 *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator==(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator!=(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<=(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>=(const qint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKnRK8qfloat16(const qint128 *lhs, const qfloat16 *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator==(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator!=(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<=(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>=(const qfloat16 &lhs, const quint128 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRK8qfloat16RKo(const qfloat16 *lhs, const quint128 *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator==(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator==(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator!=(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator!=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZltRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator<(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgtRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator>(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator<=(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZleRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator<=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

#if defined(QT_SUPPORTS_INT128)
//  bool operator>=(const quint128 &lhs, const qfloat16 &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZgeRKoRK8qfloat16(const quint128 *lhs, const qfloat16 *rhs) {
  return operator>=(*lhs, *rhs);
}
#endif  // defined(QT_SUPPORTS_INT128)

//  Written by hand on 2026-12-07, for qfloat16.__float__: the number as a
//  float, as C++ converts a qfloat16 wherever a float is taken. Qt declares
//  'operator float()' only where the compiler has no 16-bit float of its
//  own (QFLOAT16_IS_NATIVE is 0), and 'operator NativeType()' where it has
//  one, as GCC on x86-64 and on ARM; the ritual of 'operator float()' above
//  is left out there. The conversion here takes whichever Qt declares, and
//  C++ widens a native 16-bit float to a float without loss.
extern "C" Q_DECL_EXPORT
float ritual_cute_qfloat16_to_float(const qfloat16 *self) {
  return static_cast<float>(*self);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of qfloat16, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qfloat16() {
  return new QMetaType(QMetaType::fromType<qfloat16>());
}
