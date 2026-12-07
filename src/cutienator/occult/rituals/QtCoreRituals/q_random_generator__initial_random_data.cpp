//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrandom.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qrandom.h>

//  QRandomGenerator::InitialRandomData::InitialRandomData()
extern "C" Q_DECL_EXPORT
QRandomGenerator::InitialRandomData *ritual_ZN16QRandomGenerator17InitialRandomDataC1Ev() {
  return new QRandomGenerator::InitialRandomData();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRandomGenerator::InitialRandomData::~InitialRandomData()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRandomGenerator17InitialRandomDataD1Ev(
    QRandomGenerator::InitialRandomData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRandomGenerator::InitialRandomData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRandomGenerator_InitialRandomData() {
  return new QMetaType(QMetaType::fromType<QRandomGenerator::InitialRandomData>());
}
