//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpcUa/qopcuausertokenpolicy.h, Qt 6.12.0. Changes made here are lost.
#include <QtOpcUa/qopcuausertokenpolicy.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QOpcUaUserTokenPolicy::QOpcUaUserTokenPolicy()
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy *ritual_ZN21QOpcUaUserTokenPolicyC1Ev() {
  return new QOpcUaUserTokenPolicy();
}

//  QOpcUaUserTokenPolicy::QOpcUaUserTokenPolicy(const QOpcUaUserTokenPolicy
//      &a0)
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy *ritual_ZN21QOpcUaUserTokenPolicyC1ERKS_(
    const QOpcUaUserTokenPolicy *a0) {
  return new QOpcUaUserTokenPolicy(*a0);
}

//  QOpcUaUserTokenPolicy &QOpcUaUserTokenPolicy::operator=(const
//      QOpcUaUserTokenPolicy &a0)
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy *ritual_ZN21QOpcUaUserTokenPolicyaSERKS_(
    QOpcUaUserTokenPolicy *self,
    const QOpcUaUserTokenPolicy *a0) {
  return &(self->operator=(*a0));
}

//  bool QOpcUaUserTokenPolicy::operator==(const QOpcUaUserTokenPolicy &a0)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QOpcUaUserTokenPolicyeqERKS_(
    const QOpcUaUserTokenPolicy *self,
    const QOpcUaUserTokenPolicy *a0) {
  return self->operator==(*a0);
}

//  QOpcUaUserTokenPolicy::~QOpcUaUserTokenPolicy()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicyD1Ev(QOpcUaUserTokenPolicy *self) {
  delete self;
}

//  QString QOpcUaUserTokenPolicy::policyId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QOpcUaUserTokenPolicy8policyIdEv(
    const QOpcUaUserTokenPolicy *self) {
  return new QString(self->policyId());
}

//  void QOpcUaUserTokenPolicy::setPolicyId(const QString &policyId)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicy11setPolicyIdERK7QString(
    QOpcUaUserTokenPolicy *self,
    const QString *policyId) {
  self->setPolicyId(*policyId);
}

//  QOpcUaUserTokenPolicy::TokenType QOpcUaUserTokenPolicy::tokenType() const
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy::TokenType ritual_ZNK21QOpcUaUserTokenPolicy9tokenTypeEv(
    const QOpcUaUserTokenPolicy *self) {
  return self->tokenType();
}

//  void QOpcUaUserTokenPolicy::setTokenType(QOpcUaUserTokenPolicy::TokenType
//      tokenType)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicy12setTokenTypeENS_9TokenTypeE(
    QOpcUaUserTokenPolicy *self,
    QOpcUaUserTokenPolicy::TokenType tokenType) {
  self->setTokenType(tokenType);
}

//  QString QOpcUaUserTokenPolicy::issuedTokenType() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QOpcUaUserTokenPolicy15issuedTokenTypeEv(
    const QOpcUaUserTokenPolicy *self) {
  return new QString(self->issuedTokenType());
}

//  void QOpcUaUserTokenPolicy::setIssuedTokenType(const QString
//      &issuedTokenType)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicy18setIssuedTokenTypeERK7QString(
    QOpcUaUserTokenPolicy *self,
    const QString *issuedTokenType) {
  self->setIssuedTokenType(*issuedTokenType);
}

//  QString QOpcUaUserTokenPolicy::issuerEndpointUrl() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QOpcUaUserTokenPolicy17issuerEndpointUrlEv(
    const QOpcUaUserTokenPolicy *self) {
  return new QString(self->issuerEndpointUrl());
}

//  void QOpcUaUserTokenPolicy::setIssuerEndpointUrl(const QString
//      &issuerEndpointUrl)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicy20setIssuerEndpointUrlERK7QString(
    QOpcUaUserTokenPolicy *self,
    const QString *issuerEndpointUrl) {
  self->setIssuerEndpointUrl(*issuerEndpointUrl);
}

//  QString QOpcUaUserTokenPolicy::securityPolicy() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QOpcUaUserTokenPolicy14securityPolicyEv(
    const QOpcUaUserTokenPolicy *self) {
  return new QString(self->securityPolicy());
}

//  void QOpcUaUserTokenPolicy::setSecurityPolicy(const QString
//      &securityPolicy)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpcUaUserTokenPolicy17setSecurityPolicyERK7QString(
    QOpcUaUserTokenPolicy *self,
    const QString *securityPolicy) {
  self->setSecurityPolicy(*securityPolicy);
}

//  QList<QOpcUaUserTokenPolicy>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpcUaUserTokenPolicy> *ritual_list_make_QOpcUaUserTokenPolicy() {
  return new QList<QOpcUaUserTokenPolicy>();
}

//  void QList<QOpcUaUserTokenPolicy>::append(const QOpcUaUserTokenPolicy
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpcUaUserTokenPolicy(
    QList<QOpcUaUserTokenPolicy> *self,
    const QOpcUaUserTokenPolicy *element) {
  self->append(*element);
}

//  qsizetype QList<QOpcUaUserTokenPolicy>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpcUaUserTokenPolicy(
    const QList<QOpcUaUserTokenPolicy> *self) {
  return self->size();
}

//  const QOpcUaUserTokenPolicy &QList<QOpcUaUserTokenPolicy>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy *ritual_list_at_QOpcUaUserTokenPolicy(
    const QList<QOpcUaUserTokenPolicy> *self,
    long long index) {
  return new QOpcUaUserTokenPolicy(self->at(index));
}

//  QList<QOpcUaUserTokenPolicy>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpcUaUserTokenPolicy(
    QList<QOpcUaUserTokenPolicy> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QOpcUaUserTokenPolicy::TokenType>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpcUaUserTokenPolicy::TokenType> *ritual_list_make_QOpcUaUserTokenPolicy__TokenType() {
  return new QList<QOpcUaUserTokenPolicy::TokenType>();
}

//  void QList<QOpcUaUserTokenPolicy::TokenType>::append(const
//      QOpcUaUserTokenPolicy::TokenType &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpcUaUserTokenPolicy__TokenType(
    QList<QOpcUaUserTokenPolicy::TokenType> *self,
    QOpcUaUserTokenPolicy::TokenType element) {
  self->append(element);
}

//  qsizetype QList<QOpcUaUserTokenPolicy::TokenType>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpcUaUserTokenPolicy__TokenType(
    const QList<QOpcUaUserTokenPolicy::TokenType> *self) {
  return self->size();
}

//  const QOpcUaUserTokenPolicy::TokenType
//      &QList<QOpcUaUserTokenPolicy::TokenType>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QOpcUaUserTokenPolicy::TokenType ritual_list_at_QOpcUaUserTokenPolicy__TokenType(
    const QList<QOpcUaUserTokenPolicy::TokenType> *self,
    long long index) {
  return self->at(index);
}

//  QList<QOpcUaUserTokenPolicy::TokenType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpcUaUserTokenPolicy__TokenType(
    QList<QOpcUaUserTokenPolicy::TokenType> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpcUaUserTokenPolicy, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpcUaUserTokenPolicy() {
  return new QMetaType(QMetaType::fromType<QOpcUaUserTokenPolicy>());
}

//  the meta-object moc wrote for QOpcUaUserTokenPolicy, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpcUaUserTokenPolicy() {
  return &QOpcUaUserTokenPolicy::staticMetaObject;
}

//  the QMetaType of QList<QOpcUaUserTokenPolicy>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpcUaUserTokenPolicy() {
  return new QMetaType(QMetaType::fromType<QList<QOpcUaUserTokenPolicy>>());
}

//  the QMetaSequence of QList<QOpcUaUserTokenPolicy>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpcUaUserTokenPolicy() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpcUaUserTokenPolicy>>());
}

//  the QMetaType of QList<QOpcUaUserTokenPolicy::TokenType>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpcUaUserTokenPolicy__TokenType() {
  return new QMetaType(QMetaType::fromType<QList<QOpcUaUserTokenPolicy::TokenType>>());
}

//  the QMetaSequence of QList<QOpcUaUserTokenPolicy::TokenType>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpcUaUserTokenPolicy__TokenType() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpcUaUserTokenPolicy::TokenType>>());
}
