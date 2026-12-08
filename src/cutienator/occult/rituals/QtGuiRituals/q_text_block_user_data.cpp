//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtCore/qmetatype.h>

//  QTextBlockUserData::~QTextBlockUserData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QTextBlockUserDataD1Ev(QTextBlockUserData *self) {
  delete self;
}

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

//  the QMetaType of QTextBlockUserData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextBlockUserData() {
  return new QMetaType(QMetaType::fromType<QTextBlockUserData>());
}
