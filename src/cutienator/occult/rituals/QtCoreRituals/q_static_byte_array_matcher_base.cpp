//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qbytearraymatcher.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-08 (Qt's public API alone):
//  ritual_drop_QStaticByteArrayMatcherBase__QStaticByteArrayMatcherBase_Skiptable,
//  the ritual removing a QStaticByteArrayMatcherBase::Skiptable, a type Qt
//  declares private, taken out.
//  Edited by hand on 2026-12-14 (the ledger's P2):
//  ritual_ZN27QStaticByteArrayMatcherBaseC1ERKS_ added, the copy
//  constructor C++ writes itself, which the class file names and
//  RitualGenerator writes now.
#include <QtCore/qbytearraymatcher.h>
#include <QtCore/QStaticByteArrayMatcherBase>

//  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const char
//      *pattern, size_t n)
extern "C" Q_DECL_EXPORT
QStaticByteArrayMatcherBase *ritual_ZN27QStaticByteArrayMatcherBaseC1EPKcm(
    const char *pattern,
    size_t n) {
  return new QStaticByteArrayMatcherBase(pattern, n);
}

//  QStaticByteArrayMatcherBase::QStaticByteArrayMatcherBase(const
//      QStaticByteArrayMatcherBase &other)
extern "C" Q_DECL_EXPORT
QStaticByteArrayMatcherBase *ritual_ZN27QStaticByteArrayMatcherBaseC1ERKS_(
    const QStaticByteArrayMatcherBase *other) {
  return new QStaticByteArrayMatcherBase(*other);
}

//  QStaticByteArrayMatcherBase::~QStaticByteArrayMatcherBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QStaticByteArrayMatcherBaseD1Ev(
    QStaticByteArrayMatcherBase *self) {
  delete self;
}

//  qsizetype QStaticByteArrayMatcherBase::indexOfIn(const char *needle,
//      size_t nlen, const char *haystack, qsizetype hlen, qsizetype from)
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK27QStaticByteArrayMatcherBase9indexOfInEPKcmS1_xx(
    const QStaticByteArrayMatcherBase *self,
    const char *needle,
    size_t nlen,
    const char *haystack,
    qsizetype hlen,
    qsizetype from) {
  return self->indexOfIn(needle, nlen, haystack, hlen, from);
}


//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStaticByteArrayMatcherBase, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticByteArrayMatcherBase() {
  return new QMetaType(QMetaType::fromType<QStaticByteArrayMatcherBase>());
}
