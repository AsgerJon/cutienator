//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qcolor.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qcolor.h>

#if defined(Q_COMPILER_UNIFORM_INIT)
//  QColor::CT::CT()
extern "C" Q_DECL_EXPORT
QColor::CT *ritual_ZN6QColor2CTC1Ev() {
  return new QColor::CT();
}
#endif  // defined(Q_COMPILER_UNIFORM_INIT)

#if defined(Q_COMPILER_UNIFORM_INIT)
//  QColor::CT::CT(ushort a1, ushort a2, ushort a3, ushort a4, ushort a5)
extern "C" Q_DECL_EXPORT
QColor::CT *ritual_ZN6QColor2CTC1Ettttt(
    ushort a1,
    ushort a2,
    ushort a3,
    ushort a4,
    ushort a5) {
  return new QColor::CT(a1, a2, a3, a4, a5);
}
#endif  // defined(Q_COMPILER_UNIFORM_INIT)
