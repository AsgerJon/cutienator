//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>

//  QTextBlockUserData::~QTextBlockUserData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextBlockUserDataD1Ev(QTextBlockUserData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextBlockUserData::QTextBlockUserData()
extern "C" Q_DECL_EXPORT
QTextBlockUserData *ritual_ZN18QTextBlockUserDataC1Ev() {
  return new QTextBlockUserData();
}

//  QTextBlockUserData::QTextBlockUserData(const QTextBlockUserData &other)
extern "C" Q_DECL_EXPORT
QTextBlockUserData *ritual_ZN18QTextBlockUserDataC1ERKS_(
    const QTextBlockUserData *other) {
  return new QTextBlockUserData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextBlockUserData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlockUserData() {
  return new QMetaType(QMetaType::fromType<QTextBlockUserData>());
}
