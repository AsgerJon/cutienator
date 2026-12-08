//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtCore/qmetatype.h>

//  QTextFrameLayoutData::~QTextFrameLayoutData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTextFrameLayoutDataD1Ev(QTextFrameLayoutData *self) {
  delete self;
}

//  QTextFrameLayoutData::QTextFrameLayoutData()
extern "C" Q_DECL_EXPORT
QTextFrameLayoutData *ritual_ZN20QTextFrameLayoutDataC1Ev() {
  return new QTextFrameLayoutData();
}

//  QTextFrameLayoutData::QTextFrameLayoutData(const QTextFrameLayoutData
//      &other)
extern "C" Q_DECL_EXPORT
QTextFrameLayoutData *ritual_ZN20QTextFrameLayoutDataC1ERKS_(
    const QTextFrameLayoutData *other) {
  return new QTextFrameLayoutData(*other);
}

//  the QMetaType of QTextFrameLayoutData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFrameLayoutData() {
  return new QMetaType(QMetaType::fromType<QTextFrameLayoutData>());
}
