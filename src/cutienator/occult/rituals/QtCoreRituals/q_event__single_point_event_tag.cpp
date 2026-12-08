//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>
#include <QtCore/qmetatype.h>

//  QEvent::SinglePointEventTag::SinglePointEventTag()
extern "C" Q_DECL_EXPORT
QEvent::SinglePointEventTag *ritual_ZN6QEvent19SinglePointEventTagC1Ev() {
  return new QEvent::SinglePointEventTag();
}

//  QEvent::SinglePointEventTag::SinglePointEventTag(const
//      QEvent::SinglePointEventTag &other)
extern "C" Q_DECL_EXPORT
QEvent::SinglePointEventTag *ritual_ZN6QEvent19SinglePointEventTagC1ERKS0_(
    const QEvent::SinglePointEventTag *other) {
  return new QEvent::SinglePointEventTag(*other);
}

//  QEvent::SinglePointEventTag::~SinglePointEventTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent19SinglePointEventTagD1Ev(
    QEvent::SinglePointEventTag *self) {
  delete self;
}

//  the QMetaType of QEvent::SinglePointEventTag, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEvent_SinglePointEventTag() {
  return new QMetaType(QMetaType::fromType<QEvent::SinglePointEventTag>());
}
