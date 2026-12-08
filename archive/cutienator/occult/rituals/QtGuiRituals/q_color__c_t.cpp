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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QColor::CT::~CT()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QColor2CTD1Ev(QColor::CT *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColor::CT, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColor_CT() {
  return new QMetaType(QMetaType::fromType<QColor::CT>());
}
