//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/formbuilderextra_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/formbuilderextra_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFormBuilderStrings::QFormBuilderStrings()
extern "C" Q_DECL_EXPORT
QFormBuilderStrings *ritual_ZN19QFormBuilderStringsC1Ev() {
  return new QFormBuilderStrings();
}

//  const QFormBuilderStrings &QFormBuilderStrings::instance()
extern "C" Q_DECL_EXPORT
QFormBuilderStrings *ritual_ZN19QFormBuilderStrings8instanceEv() {
  return new QFormBuilderStrings(QFormBuilderStrings::instance());
}

//  QFormBuilderStrings::~QFormBuilderStrings()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFormBuilderStringsD1Ev(QFormBuilderStrings *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFormBuilderStrings::QFormBuilderStrings(const QFormBuilderStrings
//      &other)
extern "C" Q_DECL_EXPORT
QFormBuilderStrings *ritual_ZN19QFormBuilderStringsC1ERKS_(
    const QFormBuilderStrings *other) {
  return new QFormBuilderStrings(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFormBuilderStrings, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormBuilderStrings() {
  return new QMetaType(QMetaType::fromType<QFormBuilderStrings>());
}
