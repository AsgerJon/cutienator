//  Written by dev_tooling.RitualGenerator from the records of QtXml/qdom.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtXml/qtxmlglobal.h>
#if QT_CONFIG(dom)
#if QT_CONFIG(dom)
#include <QtXml/qdom.h>
#include <QtCore/qstring.h>

//  QDomImplementation::QDomImplementation()
extern "C" Q_DECL_EXPORT
QDomImplementation *ritual_ZN18QDomImplementationC1Ev() {
  return new QDomImplementation();
}

//  QDomImplementation::QDomImplementation(const QDomImplementation
//      &implementation)
extern "C" Q_DECL_EXPORT
QDomImplementation *ritual_ZN18QDomImplementationC1ERKS_(
    const QDomImplementation *implementation) {
  return new QDomImplementation(*implementation);
}

//  QDomImplementation::~QDomImplementation()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomImplementationD1Ev(QDomImplementation *self) {
  delete self;
}

//  QDomImplementation &QDomImplementation::operator=(const
//      QDomImplementation &other)
extern "C" Q_DECL_EXPORT
QDomImplementation *ritual_ZN18QDomImplementationaSERKS_(
    QDomImplementation *self,
    const QDomImplementation *other) {
  return &(self->operator=(*other));
}

//  bool QDomImplementation::operator==(const QDomImplementation &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomImplementationeqERKS_(
    const QDomImplementation *self,
    const QDomImplementation *other) {
  return self->operator==(*other);
}

//  bool QDomImplementation::operator!=(const QDomImplementation &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomImplementationneERKS_(
    const QDomImplementation *self,
    const QDomImplementation *other) {
  return self->operator!=(*other);
}

//  bool QDomImplementation::hasFeature(const QString &feature, const QString
//      &version) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QDomImplementation10hasFeatureERK7QStringS2_(
    const QDomImplementation *self,
    const QString *feature,
    const QString *version) {
  return self->hasFeature(*feature, *version);
}

//  QDomDocumentType QDomImplementation::createDocumentType(const QString
//      &qName, const QString &publicId, const QString &systemId)
extern "C" Q_DECL_EXPORT
QDomDocumentType *ritual_ZN18QDomImplementation18createDocumentTypeERK7QStringS2_S2_(
    QDomImplementation *self,
    const QString *qName,
    const QString *publicId,
    const QString *systemId) {
  return new QDomDocumentType(
      self->createDocumentType(
          *qName,
          *publicId,
          *systemId));
}

//  QDomDocument QDomImplementation::createDocument(const QString &nsURI,
//      const QString &qName, const QDomDocumentType &doctype)
extern "C" Q_DECL_EXPORT
QDomDocument *ritual_ZN18QDomImplementation14createDocumentERK7QStringS2_RK16QDomDocumentType(
    QDomImplementation *self,
    const QString *nsURI,
    const QString *qName,
    const QDomDocumentType *doctype) {
  return new QDomDocument(self->createDocument(*nsURI, *qName, *doctype));
}

//  InvalidDataPolicy QDomImplementation::invalidDataPolicy()
extern "C" Q_DECL_EXPORT
QDomImplementation::InvalidDataPolicy ritual_ZN18QDomImplementation17invalidDataPolicyEv() {
  return QDomImplementation::invalidDataPolicy();
}

//  void QDomImplementation::setInvalidDataPolicy(InvalidDataPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDomImplementation20setInvalidDataPolicyENS_17InvalidDataPolicyE(
    QDomImplementation::InvalidDataPolicy policy) {
  QDomImplementation::setInvalidDataPolicy(policy);
}

//  bool QDomImplementation::isNull()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QDomImplementation6isNullEv(QDomImplementation *self) {
  return self->isNull();
}

//  QDomImplementation::QDomImplementation(QDomImplementationPrivate *a0)
extern "C" Q_DECL_EXPORT
QDomImplementation *ritual_ZN18QDomImplementationC1EP25QDomImplementationPrivate(
    QDomImplementationPrivate *a0) {
  return new QDomImplementation(a0);
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  reads the data member QDomImplementationPrivate *
//      QDomImplementation::impl
extern "C" Q_DECL_EXPORT
QDomImplementationPrivate *ritual_get_18QDomImplementation4impl(
    QDomImplementation *self) {
  return self->impl;
}

//  writes the data member QDomImplementationPrivate *
//      QDomImplementation::impl
extern "C" Q_DECL_EXPORT
void ritual_set_18QDomImplementation4impl(
    QDomImplementation *self,
    QDomImplementationPrivate *value) {
  self->impl = value;
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dom)
#if QT_CONFIG(dom)

//  the QMetaType of QDomImplementation, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDomImplementation() {
  return new QMetaType(QMetaType::fromType<QDomImplementation>());
}

#endif  // QT_CONFIG(dom)
#endif  // QT_CONFIG(dom)
