//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>
#include <QtCore/qmetatype.h>

//  QEvent::InputEventTag::InputEventTag()
extern "C" Q_DECL_EXPORT
QEvent::InputEventTag *ritual_ZN6QEvent13InputEventTagC1Ev() {
  return new QEvent::InputEventTag();
}

//  QEvent::InputEventTag::InputEventTag(const QEvent::InputEventTag &other)
extern "C" Q_DECL_EXPORT
QEvent::InputEventTag *ritual_ZN6QEvent13InputEventTagC1ERKS0_(
    const QEvent::InputEventTag *other) {
  return new QEvent::InputEventTag(*other);
}

//  QEvent::InputEventTag::~InputEventTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent13InputEventTagD1Ev(QEvent::InputEventTag *self) {
  delete self;
}

//  the QMetaType of QEvent::InputEventTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEvent_InputEventTag() {
  return new QMetaType(QMetaType::fromType<QEvent::InputEventTag>());
}
