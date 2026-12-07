//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qbytearraymatcher.h>

//  QByteArrayMatcher::Data::Data()
extern "C" Q_DECL_EXPORT
QByteArrayMatcher::Data *ritual_ZN17QByteArrayMatcher4DataC1Ev() {
  return new QByteArrayMatcher::Data();
}

//  reads the data member const uchar * QByteArrayMatcher::Data::p
extern "C" Q_DECL_EXPORT
const uchar *ritual_get_17QByteArrayMatcher4Data1p(
    QByteArrayMatcher::Data *self) {
  return self->p;
}

//  writes the data member const uchar * QByteArrayMatcher::Data::p
extern "C" Q_DECL_EXPORT
void ritual_set_17QByteArrayMatcher4Data1p(
    QByteArrayMatcher::Data *self,
    const uchar *value) {
  self->p = value;
}

//  reads the data member qsizetype QByteArrayMatcher::Data::l
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QByteArrayMatcher4Data1l(
    QByteArrayMatcher::Data *self) {
  return self->l;
}

//  writes the data member qsizetype QByteArrayMatcher::Data::l
extern "C" Q_DECL_EXPORT
void ritual_set_17QByteArrayMatcher4Data1l(
    QByteArrayMatcher::Data *self,
    qsizetype value) {
  self->l = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QByteArrayMatcher::Data::~Data()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QByteArrayMatcher4DataD1Ev(QByteArrayMatcher::Data *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QByteArrayMatcher::Data, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QByteArrayMatcher_Data() {
  return new QMetaType(QMetaType::fromType<QByteArrayMatcher::Data>());
}
