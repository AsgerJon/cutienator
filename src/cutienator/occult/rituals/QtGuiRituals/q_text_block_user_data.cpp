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
