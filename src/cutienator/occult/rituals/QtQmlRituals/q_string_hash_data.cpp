//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qstringhash_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qstringhash_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QStringHashData::QStringHashData()
extern "C" Q_DECL_EXPORT
QStringHashData *ritual_ZN15QStringHashDataC1Ev() {
  return new QStringHashData();
}

//  QStringHashData::~QStringHashData()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashDataD1Ev(QStringHashData *self) {
  delete self;
}

//  void QStringHashData::rehashToBits(short bits)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashData12rehashToBitsEs(
    QStringHashData *self,
    short bits) {
  self->rehashToBits(bits);
}

//  void QStringHashData::rehashToSize(int size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashData12rehashToSizeEi(
    QStringHashData *self,
    int size) {
  self->rehashToSize(size);
}

//  void QStringHashData::rehashNode(QStringHashNode **newBuckets, int nb,
//      QStringHashNode *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStringHashData10rehashNodeEPP15QStringHashNodeiS1_(
    QStringHashData *self,
    QStringHashNode **newBuckets,
    int nb,
    QStringHashNode *node) {
  self->rehashNode(newBuckets, nb, node);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringHashNode ** QStringHashData::buckets
extern "C" Q_DECL_EXPORT
QStringHashNode **ritual_get_15QStringHashData7buckets(
    QStringHashData *self) {
  return self->buckets;
}

//  writes the data member QStringHashNode ** QStringHashData::buckets
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashData7buckets(
    QStringHashData *self,
    QStringHashNode **value) {
  self->buckets = value;
}

//  reads the data member int QStringHashData::numBuckets
extern "C" Q_DECL_EXPORT
int ritual_get_15QStringHashData10numBuckets(QStringHashData *self) {
  return self->numBuckets;
}

//  writes the data member int QStringHashData::numBuckets
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashData10numBuckets(
    QStringHashData *self,
    int value) {
  self->numBuckets = value;
}

//  reads the data member int QStringHashData::size
extern "C" Q_DECL_EXPORT
int ritual_get_15QStringHashData4size(QStringHashData *self) {
  return self->size;
}

//  writes the data member int QStringHashData::size
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashData4size(QStringHashData *self, int value) {
  self->size = value;
}

//  reads the data member short QStringHashData::numBits
extern "C" Q_DECL_EXPORT
short ritual_get_15QStringHashData7numBits(QStringHashData *self) {
  return self->numBits;
}

//  writes the data member short QStringHashData::numBits
extern "C" Q_DECL_EXPORT
void ritual_set_15QStringHashData7numBits(
    QStringHashData *self,
    short value) {
  self->numBits = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStringHashData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringHashData() {
  return new QMetaType(QMetaType::fromType<QStringHashData>());
}
