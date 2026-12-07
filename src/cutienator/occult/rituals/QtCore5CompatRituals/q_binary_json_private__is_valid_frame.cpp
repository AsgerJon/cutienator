//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore5Compat/QtCore5Compat>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore5Compat/private/qbinaryjson_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const Base *b, uint sz)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::IsValidFrame *ritual_ZN18QBinaryJsonPrivate12IsValidFrameC1EPKNS_4BaseEj(
    const QBinaryJsonPrivate::Base *b,
    uint sz) {
  return new QBinaryJsonPrivate::IsValidFrame(b, sz);
}

//  QBinaryJsonPrivate::IsValidFrame::~IsValidFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QBinaryJsonPrivate12IsValidFrameD1Ev(
    QBinaryJsonPrivate::IsValidFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QBinaryJsonPrivate::IsValidFrame::IsValidFrame(const
//      QBinaryJsonPrivate::IsValidFrame &other)
extern "C" Q_DECL_EXPORT
QBinaryJsonPrivate::IsValidFrame *ritual_ZN18QBinaryJsonPrivate12IsValidFrameC1ERKS0_(
    const QBinaryJsonPrivate::IsValidFrame *other) {
  return new QBinaryJsonPrivate::IsValidFrame(*other);
}

//  reads the data member const Base * QBinaryJsonPrivate::IsValidFrame::base
extern "C" Q_DECL_EXPORT
const QBinaryJsonPrivate::Base *ritual_get_18QBinaryJsonPrivate12IsValidFrame4base(
    QBinaryJsonPrivate::IsValidFrame *self) {
  return self->base;
}

//  writes the data member const Base *
//      QBinaryJsonPrivate::IsValidFrame::base
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate12IsValidFrame4base(
    QBinaryJsonPrivate::IsValidFrame *self,
    const QBinaryJsonPrivate::Base *value) {
  self->base = value;
}

//  reads the data member uint QBinaryJsonPrivate::IsValidFrame::size
extern "C" Q_DECL_EXPORT
uint ritual_get_18QBinaryJsonPrivate12IsValidFrame4size(
    QBinaryJsonPrivate::IsValidFrame *self) {
  return self->size;
}

//  writes the data member uint QBinaryJsonPrivate::IsValidFrame::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QBinaryJsonPrivate12IsValidFrame4size(
    QBinaryJsonPrivate::IsValidFrame *self,
    uint value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QBinaryJsonPrivate::IsValidFrame, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QBinaryJsonPrivate_IsValidFrame() {
  return new QMetaType(QMetaType::fromType<QBinaryJsonPrivate::IsValidFrame>());
}
