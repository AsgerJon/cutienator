//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>

//  QTextFrameLayoutData::~QTextFrameLayoutData()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTextFrameLayoutDataD1Ev(QTextFrameLayoutData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextFrameLayoutData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextFrameLayoutData() {
  return new QMetaType(QMetaType::fromType<QTextFrameLayoutData>());
}
