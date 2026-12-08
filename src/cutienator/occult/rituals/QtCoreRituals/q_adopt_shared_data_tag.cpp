//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qshareddata.h>
#include <QtCore/qmetatype.h>

//  QAdoptSharedDataTag::QAdoptSharedDataTag()
extern "C" Q_DECL_EXPORT
QAdoptSharedDataTag *ritual_ZN19QAdoptSharedDataTagC1Ev() {
  return new QAdoptSharedDataTag();
}

//  QAdoptSharedDataTag::QAdoptSharedDataTag(const QAdoptSharedDataTag
//      &other)
extern "C" Q_DECL_EXPORT
QAdoptSharedDataTag *ritual_ZN19QAdoptSharedDataTagC1ERKS_(
    const QAdoptSharedDataTag *other) {
  return new QAdoptSharedDataTag(*other);
}

//  QAdoptSharedDataTag::~QAdoptSharedDataTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAdoptSharedDataTagD1Ev(QAdoptSharedDataTag *self) {
  delete self;
}

//  the QMetaType of QAdoptSharedDataTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAdoptSharedDataTag() {
  return new QMetaType(QMetaType::fromType<QAdoptSharedDataTag>());
}
