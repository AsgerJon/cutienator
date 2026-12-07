//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>

//  QEvent::PointerEventTag::PointerEventTag()
extern "C" Q_DECL_EXPORT
QEvent::PointerEventTag *ritual_ZN6QEvent15PointerEventTagC1Ev() {
  return new QEvent::PointerEventTag();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QEvent::PointerEventTag::~PointerEventTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent15PointerEventTagD1Ev(QEvent::PointerEventTag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QEvent::PointerEventTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEvent_PointerEventTag() {
  return new QMetaType(QMetaType::fromType<QEvent::PointerEventTag>());
}
