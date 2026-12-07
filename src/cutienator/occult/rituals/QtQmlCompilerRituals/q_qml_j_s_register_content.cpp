//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsregistercontent_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsregistercontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QQmlJSRegisterContent::QQmlJSRegisterContent()
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZN21QQmlJSRegisterContentC1Ev() {
  return new QQmlJSRegisterContent();
}

//  bool QQmlJSRegisterContent::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent6isNullEv(
    const QQmlJSRegisterContent *self) {
  return self->isNull();
}

//  bool QQmlJSRegisterContent::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent7isValidEv(
    const QQmlJSRegisterContent *self) {
  return self->isValid();
}

//  bool QQmlJSRegisterContent::isList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent6isListEv(
    const QQmlJSRegisterContent *self) {
  return self->isList();
}

//  bool QQmlJSRegisterContent::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent10isWritableEv(
    const QQmlJSRegisterContent *self) {
  return self->isWritable();
}

//  ContentVariant QQmlJSRegisterContent::variant() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent::ContentVariant ritual_ZNK21QQmlJSRegisterContent7variantEv(
    const QQmlJSRegisterContent *self) {
  return self->variant();
}

//  QString QQmlJSRegisterContent::descriptiveName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQmlJSRegisterContent15descriptiveNameEv(
    const QQmlJSRegisterContent *self) {
  return new QString(self->descriptiveName());
}

//  QString QQmlJSRegisterContent::containedTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQmlJSRegisterContent17containedTypeNameEv(
    const QQmlJSRegisterContent *self) {
  return new QString(self->containedTypeName());
}

//  int QQmlJSRegisterContent::resultLookupIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QQmlJSRegisterContent17resultLookupIndexEv(
    const QQmlJSRegisterContent *self) {
  return self->resultLookupIndex();
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::storedType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent10storedTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->storedType());
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::containedType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent13containedTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->containedType());
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::scopeType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent9scopeTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->scopeType());
}

//  bool QQmlJSRegisterContent::contains(const QQmlJSScope::ConstPtr &type)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent8containsERK22QDeferredSharedPointerIK11QQmlJSScopeE(
    const QQmlJSRegisterContent *self,
    const QQmlJSScope::ConstPtr *type) {
  return self->contains(*type);
}

//  bool QQmlJSRegisterContent::isStoredIn(const QQmlJSScope::ConstPtr &type)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent10isStoredInERK22QDeferredSharedPointerIK11QQmlJSScopeE(
    const QQmlJSRegisterContent *self,
    const QQmlJSScope::ConstPtr *type) {
  return self->isStoredIn(*type);
}

//  bool QQmlJSRegisterContent::isType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent6isTypeEv(
    const QQmlJSRegisterContent *self) {
  return self->isType();
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::type() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent4typeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->type());
}

//  bool QQmlJSRegisterContent::isProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent10isPropertyEv(
    const QQmlJSRegisterContent *self) {
  return self->isProperty();
}

//  QQmlJSMetaProperty QQmlJSRegisterContent::property() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_ZNK21QQmlJSRegisterContent8propertyEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSMetaProperty(self->property());
}

//  int QQmlJSRegisterContent::baseLookupIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QQmlJSRegisterContent15baseLookupIndexEv(
    const QQmlJSRegisterContent *self) {
  return self->baseLookupIndex();
}

//  bool QQmlJSRegisterContent::isEnumeration() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent13isEnumerationEv(
    const QQmlJSRegisterContent *self) {
  return self->isEnumeration();
}

//  QQmlJSMetaEnum QQmlJSRegisterContent::enumeration() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZNK21QQmlJSRegisterContent11enumerationEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSMetaEnum(self->enumeration());
}

//  QString QQmlJSRegisterContent::enumMember() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QQmlJSRegisterContent10enumMemberEv(
    const QQmlJSRegisterContent *self) {
  return new QString(self->enumMember());
}

//  bool QQmlJSRegisterContent::isMethod() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent8isMethodEv(
    const QQmlJSRegisterContent *self) {
  return self->isMethod();
}

//  QList<QQmlJSMetaMethod> QQmlJSRegisterContent::method() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod> *ritual_ZNK21QQmlJSRegisterContent6methodEv(
    const QQmlJSRegisterContent *self) {
  return new QList<QQmlJSMetaMethod>(self->method());
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::methodType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent10methodTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->methodType());
}

//  bool QQmlJSRegisterContent::isImportNamespace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent17isImportNamespaceEv(
    const QQmlJSRegisterContent *self) {
  return self->isImportNamespace();
}

//  uint QQmlJSRegisterContent::importNamespace() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK21QQmlJSRegisterContent15importNamespaceEv(
    const QQmlJSRegisterContent *self) {
  return self->importNamespace();
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::importNamespaceType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent19importNamespaceTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->importNamespaceType());
}

//  bool QQmlJSRegisterContent::isConversion() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent12isConversionEv(
    const QQmlJSRegisterContent *self) {
  return self->isConversion();
}

//  QQmlJSScope::ConstPtr QQmlJSRegisterContent::conversionResultType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK21QQmlJSRegisterContent20conversionResultTypeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSScope::ConstPtr(self->conversionResultType());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::conversionResultScope()
//      const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent21conversionResultScopeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->conversionResultScope());
}

//  const QList<QQmlJSRegisterContent>
//      &QQmlJSRegisterContent::conversionOrigins() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSRegisterContent> *ritual_ZNK21QQmlJSRegisterContent17conversionOriginsEv(
    const QQmlJSRegisterContent *self) {
  return new QList<QQmlJSRegisterContent>(self->conversionOrigins());
}

//  bool QQmlJSRegisterContent::isMethodCall() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent12isMethodCallEv(
    const QQmlJSRegisterContent *self) {
  return self->isMethodCall();
}

//  QQmlJSMetaMethod QQmlJSRegisterContent::methodCall() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_ZNK21QQmlJSRegisterContent10methodCallEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSMetaMethod(self->methodCall());
}

//  bool QQmlJSRegisterContent::isJavaScriptReturnValue() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQmlJSRegisterContent23isJavaScriptReturnValueEv(
    const QQmlJSRegisterContent *self) {
  return self->isJavaScriptReturnValue();
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::attacher() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent8attacherEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->attacher());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::attachee() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent8attacheeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->attachee());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::scope() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent5scopeEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->scope());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::storage() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent7storageEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->storage());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::original() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent8originalEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->original());
}

//  QQmlJSRegisterContent QQmlJSRegisterContent::shadowed() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZNK21QQmlJSRegisterContent8shadowedEv(
    const QQmlJSRegisterContent *self) {
  return new QQmlJSRegisterContent(self->shadowed());
}

//  quintptr QQmlJSRegisterContent::id() const
extern "C" Q_DECL_EXPORT
quintptr ritual_ZNK21QQmlJSRegisterContent2idEv(
    const QQmlJSRegisterContent *self) {
  return self->id();
}

//  QQmlJSRegisterContent::QQmlJSRegisterContent(QQmlJSRegisterContentPrivate
//      *dd)
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZN21QQmlJSRegisterContentC1EP28QQmlJSRegisterContentPrivate(
    QQmlJSRegisterContentPrivate *dd) {
  return new QQmlJSRegisterContent(dd);
}

//  bool operator==(QQmlJSRegisterContent a, QQmlJSRegisterContent b)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq21QQmlJSRegisterContentS_(
    const QQmlJSRegisterContent *a,
    const QQmlJSRegisterContent *b) {
  return operator==(*a, *b);
}

//  bool operator!=(QQmlJSRegisterContent a, QQmlJSRegisterContent b)
extern "C" Q_DECL_EXPORT
bool ritual_Zne21QQmlJSRegisterContentS_(
    const QQmlJSRegisterContent *a,
    const QQmlJSRegisterContent *b) {
  return operator!=(*a, *b);
}

//  QQmlJSRegisterContent::~QQmlJSRegisterContent()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQmlJSRegisterContentD1Ev(QQmlJSRegisterContent *self) {
  delete self;
}

//  QList<QQmlJSRegisterContent>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSRegisterContent> *ritual_list_make_QQmlJSRegisterContent() {
  return new QList<QQmlJSRegisterContent>();
}

//  void QList<QQmlJSRegisterContent>::append(const QQmlJSRegisterContent
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSRegisterContent(
    QList<QQmlJSRegisterContent> *self,
    const QQmlJSRegisterContent *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSRegisterContent>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSRegisterContent(
    const QList<QQmlJSRegisterContent> *self) {
  return self->size();
}

//  const QQmlJSRegisterContent &QList<QQmlJSRegisterContent>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_list_at_QQmlJSRegisterContent(
    const QList<QQmlJSRegisterContent> *self,
    long long index) {
  return new QQmlJSRegisterContent(self->at(index));
}

//  QList<QQmlJSRegisterContent>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSRegisterContent(
    QList<QQmlJSRegisterContent> *self) {
  delete self;
}

//  a QQmlJSScope::ConstPtr a ritual of QQmlJSRegisterContent gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSRegisterContent__QQmlJSScope_ConstPtr(
    QQmlJSScope::ConstPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSRegisterContent::QQmlJSRegisterContent(const QQmlJSRegisterContent
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_ZN21QQmlJSRegisterContentC1ERKS_(
    const QQmlJSRegisterContent *other) {
  return new QQmlJSRegisterContent(*other);
}

//  reads the data member QQmlJSRegisterContentPrivate *
//      QQmlJSRegisterContent::d
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContentPrivate *ritual_get_21QQmlJSRegisterContent1d(
    QQmlJSRegisterContent *self) {
  return self->d;
}

//  writes the data member QQmlJSRegisterContentPrivate *
//      QQmlJSRegisterContent::d
extern "C" Q_DECL_EXPORT
void ritual_set_21QQmlJSRegisterContent1d(
    QQmlJSRegisterContent *self,
    QQmlJSRegisterContentPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQmlJSRegisterContent>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQmlJSRegisterContent> *ritual_qset_make_QQmlJSRegisterContent() {
  return new QSet<QQmlJSRegisterContent>();
}

//  void QSet<QQmlJSRegisterContent>::insert(const QQmlJSRegisterContent
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQmlJSRegisterContent(
    QSet<QQmlJSRegisterContent> *self,
    const QQmlJSRegisterContent *element) {
  self->insert(*element);
}

//  qsizetype QSet<QQmlJSRegisterContent>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQmlJSRegisterContent(
    const QSet<QQmlJSRegisterContent> *self) {
  return self->size();
}

//  const QQmlJSRegisterContent
//      &QSet<QQmlJSRegisterContent>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_qset_at_QQmlJSRegisterContent(
    const QSet<QQmlJSRegisterContent> *self,
    long long index) {
  return new QQmlJSRegisterContent(*std::next(self->cbegin(), index));
}

//  QSet<QQmlJSRegisterContent>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQmlJSRegisterContent(
    QSet<QQmlJSRegisterContent> *self) {
  delete self;
}

//  QHash<int, QQmlJSRegisterContent>: QHash<int, QQmlJSRegisterContent>()
extern "C" Q_DECL_EXPORT
QHash<int, QQmlJSRegisterContent> *ritual_map_make_QHash_int_QQmlJSRegisterContent() {
  return new QHash<int, QQmlJSRegisterContent>();
}

//  QHash<int, QQmlJSRegisterContent>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QQmlJSRegisterContent(
    QHash<int, QQmlJSRegisterContent> *self,
    int key,
    const QQmlJSRegisterContent *value) {
  self->insert(key, *value);
}

//  QHash<int, QQmlJSRegisterContent>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QQmlJSRegisterContent(
    const QHash<int, QQmlJSRegisterContent> *self) {
  return self->size();
}

//  QHash<int, QQmlJSRegisterContent>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QQmlJSRegisterContent(
    const QHash<int, QQmlJSRegisterContent> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QQmlJSRegisterContent>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_map_value_QHash_int_QQmlJSRegisterContent(
    const QHash<int, QQmlJSRegisterContent> *self,
    long long index) {
  return new QQmlJSRegisterContent(*std::next(self->constBegin(), index));
}

//  QHash<int, QQmlJSRegisterContent>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QQmlJSRegisterContent(
    const QHash<int, QQmlJSRegisterContent> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QQmlJSRegisterContent>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlJSRegisterContent *ritual_map_get_QHash_int_QQmlJSRegisterContent(
    const QHash<int, QQmlJSRegisterContent> *self,
    int key) {
  return new QQmlJSRegisterContent(self->value(key));
}

//  QHash<int, QQmlJSRegisterContent>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QQmlJSRegisterContent(
    QHash<int, QQmlJSRegisterContent> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSRegisterContent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSRegisterContent() {
  return new QMetaType(QMetaType::fromType<QQmlJSRegisterContent>());
}

//  the QMetaType of QList<QQmlJSRegisterContent>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSRegisterContent() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSRegisterContent>>());
}

//  the QMetaSequence of QList<QQmlJSRegisterContent>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSRegisterContent() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSRegisterContent>>());
}

//  the QMetaType of QSet<QQmlJSRegisterContent>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQmlJSRegisterContent() {
  return new QMetaType(QMetaType::fromType<QSet<QQmlJSRegisterContent>>());
}

//  the QMetaSequence of QSet<QQmlJSRegisterContent>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQmlJSRegisterContent() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQmlJSRegisterContent>>());
}

//  the QMetaType of QHash<int, QQmlJSRegisterContent>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QQmlJSRegisterContent() {
  return new QMetaType(QMetaType::fromType<QHash<int, QQmlJSRegisterContent>>());
}

//  the QMetaAssociation of QHash<int, QQmlJSRegisterContent>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QQmlJSRegisterContent() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QQmlJSRegisterContent>>());
}
