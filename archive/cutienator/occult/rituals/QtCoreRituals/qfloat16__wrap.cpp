//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qfloat16.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qmetatype.h>

//  qfloat16::Wrap::Wrap(int value)
extern "C" Q_DECL_EXPORT
qfloat16::Wrap *ritual_ZN8qfloat164WrapC1Ei(int value) {
  return new qfloat16::Wrap(value);
}

//  reads the data member quint16 qfloat16::Wrap::b16
extern "C" Q_DECL_EXPORT
quint16 ritual_get_8qfloat164Wrap3b16(qfloat16::Wrap *self) {
  return self->b16;
}

//  writes the data member quint16 qfloat16::Wrap::b16
extern "C" Q_DECL_EXPORT
void ritual_set_8qfloat164Wrap3b16(qfloat16::Wrap *self, quint16 value) {
  self->b16 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qfloat16::Wrap::~Wrap()
extern "C" Q_DECL_EXPORT
void ritual_ZN8qfloat164WrapD1Ev(qfloat16::Wrap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of qfloat16::Wrap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qfloat16_Wrap() {
  return new QMetaType(QMetaType::fromType<qfloat16::Wrap>());
}
