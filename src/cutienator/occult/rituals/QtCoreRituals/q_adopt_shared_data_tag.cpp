//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qshareddata.h>

//  QAdoptSharedDataTag::QAdoptSharedDataTag()
extern "C" Q_DECL_EXPORT
QAdoptSharedDataTag *ritual_ZN19QAdoptSharedDataTagC1Ev() {
  return new QAdoptSharedDataTag();
}

//  QAdoptSharedDataTag::~QAdoptSharedDataTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAdoptSharedDataTagD1Ev(QAdoptSharedDataTag *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAdoptSharedDataTag::QAdoptSharedDataTag(const QAdoptSharedDataTag
//      &other)
extern "C" Q_DECL_EXPORT
QAdoptSharedDataTag *ritual_ZN19QAdoptSharedDataTagC1ERKS_(
    const QAdoptSharedDataTag *other) {
  return new QAdoptSharedDataTag(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAdoptSharedDataTag, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAdoptSharedDataTag() {
  return new QMetaType(QMetaType::fromType<QAdoptSharedDataTag>());
}
