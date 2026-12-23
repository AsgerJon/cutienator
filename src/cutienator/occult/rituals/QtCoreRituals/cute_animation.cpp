//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P225): how a QPropertyAnimation goes from one whole number to another.
//  Qt knows it for an 'int' and an 'unsigned int' alone. A 'Property(int)'
//  of a program is a 'qlonglong', which holds every int it may be set to, and
//  one of a sized number is of its type: Qt set each to 0 at every step. The
//  rule for each is told Qt as this target file is opened, the way a program
//  in C++ tells it, by 'qRegisterAnimationInterpolator'.
#include <QtCore/qglobal.h>
#if QT_CONFIG(animation)
#include <QtCore/qvariant.h>
#include <QtCore/qvariantanimation.h>
#include <limits>

namespace {

//  As Qt has it for an 'int', the numbers cut toward zero. A QEasingCurve may
//  lead past the two ends, so what the type cannot hold is its last number.
template <typename Number>
QVariant cuteBetween(const Number &from, const Number &to, qreal progress) {
  if (progress == 1)
    return QVariant::fromValue(to);
  const qreal found = qreal(from) + (qreal(to) - qreal(from)) * progress;
  constexpr Number least = std::numeric_limits<Number>::lowest();
  constexpr Number most = std::numeric_limits<Number>::max();
  if (!(found > qreal(least)))
    return QVariant::fromValue(least);
  if (!(found < qreal(most)))
    return QVariant::fromValue(most);
  return QVariant::fromValue(Number(found));
}

template <typename... Number>
bool cuteTellAnimations() {
  (qRegisterAnimationInterpolator<Number>(&cuteBetween<Number>), ...);
  return true;
}

const bool cuteAnimationsTold = cuteTellAnimations<
    signed char, uchar, short, ushort, qlonglong, qulonglong>();

}  // namespace

//  Says whether that was done, for its test.
extern "C" Q_DECL_EXPORT
bool ritual_cute_animations_told() { return cuteAnimationsTold; }
#endif  // QT_CONFIG(animation)
