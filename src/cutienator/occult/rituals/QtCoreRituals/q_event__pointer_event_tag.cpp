//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>
#include <QtCore/qmetatype.h>

//  QEvent::PointerEventTag::PointerEventTag()
extern "C" Q_DECL_EXPORT
QEvent::PointerEventTag *ritual_ZN6QEvent15PointerEventTagC1Ev() {
  return new QEvent::PointerEventTag();
}

//  QEvent::PointerEventTag::PointerEventTag(const QEvent::PointerEventTag
//      &other)
extern "C" Q_DECL_EXPORT
QEvent::PointerEventTag *ritual_ZN6QEvent15PointerEventTagC1ERKS0_(
    const QEvent::PointerEventTag *other) {
  return new QEvent::PointerEventTag(*other);
}

//  QEvent::PointerEventTag::~PointerEventTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent15PointerEventTagD1Ev(QEvent::PointerEventTag *self) {
  delete self;
}

//  the QMetaType of QEvent::PointerEventTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEvent_PointerEventTag() {
  return new QMetaType(QMetaType::fromType<QEvent::PointerEventTag>());
}
