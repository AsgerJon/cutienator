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
