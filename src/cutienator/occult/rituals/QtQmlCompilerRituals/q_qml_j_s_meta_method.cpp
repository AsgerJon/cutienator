//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtQmlCompiler/private/qqmljsannotation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/QSharedPointer>
#include <QtCore/QWeakPointer>
#include <utility>
#include <QtCore/QList>

//  QQmlJSMetaMethod::QQmlJSMetaMethod()
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_ZN16QQmlJSMetaMethodC1Ev() {
  return new QQmlJSMetaMethod();
}

//  QQmlJSMetaMethod::QQmlJSMetaMethod(QString name, QString returnType)
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_ZN16QQmlJSMetaMethodC1E7QStringS0_(
    const QString *name,
    const QString *returnType) {
  return new QQmlJSMetaMethod(*name, *returnType);
}

//  QString QQmlJSMetaMethod::methodName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQmlJSMetaMethod10methodNameEv(
    const QQmlJSMetaMethod *self) {
  return new QString(self->methodName());
}

//  void QQmlJSMetaMethod::setMethodName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod13setMethodNameERK7QString(
    QQmlJSMetaMethod *self,
    const QString *name) {
  self->setMethodName(*name);
}

//  QQmlJS::SourceLocation QQmlJSMetaMethod::sourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK16QQmlJSMetaMethod14sourceLocationEv(
    const QQmlJSMetaMethod *self) {
  return new QQmlJS::SourceLocation(self->sourceLocation());
}

//  void QQmlJSMetaMethod::setSourceLocation(QQmlJS::SourceLocation location)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod17setSourceLocationEN6QQmlJS14SourceLocationE(
    QQmlJSMetaMethod *self,
    const QQmlJS::SourceLocation *location) {
  self->setSourceLocation(*location);
}

//  QQmlJSMetaReturnType QQmlJSMetaMethod::returnValue() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter *ritual_ZNK16QQmlJSMetaMethod11returnValueEv(
    const QQmlJSMetaMethod *self) {
  return new QQmlJSMetaParameter(self->returnValue());
}

//  void QQmlJSMetaMethod::setReturnValue(const QQmlJSMetaReturnType
//      returnValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod14setReturnValueE19QQmlJSMetaParameter(
    QQmlJSMetaMethod *self,
    const QQmlJSMetaParameter *returnValue) {
  self->setReturnValue(*returnValue);
}

//  QString QQmlJSMetaMethod::returnTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQmlJSMetaMethod14returnTypeNameEv(
    const QQmlJSMetaMethod *self) {
  return new QString(self->returnTypeName());
}

//  void QQmlJSMetaMethod::setReturnTypeName(const QString &typeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod17setReturnTypeNameERK7QString(
    QQmlJSMetaMethod *self,
    const QString *typeName) {
  self->setReturnTypeName(*typeName);
}

//  QSharedPointer<const QQmlJSScope> QQmlJSMetaMethod::returnType() const
extern "C" Q_DECL_EXPORT
QSharedPointer<const QQmlJSScope> *ritual_ZNK16QQmlJSMetaMethod10returnTypeEv(
    const QQmlJSMetaMethod *self) {
  return new QSharedPointer<const QQmlJSScope>(self->returnType());
}

//  void QQmlJSMetaMethod::setReturnType(QWeakPointer<const QQmlJSScope>
//      type)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod13setReturnTypeE12QWeakPointerIK11QQmlJSScopeE(
    QQmlJSMetaMethod *self,
    const QWeakPointer<const QQmlJSScope> *type) {
  self->setReturnType(*type);
}

//  QList<QQmlJSMetaParameter> QQmlJSMetaMethod::parameters() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaParameter> *ritual_ZNK16QQmlJSMetaMethod10parametersEv(
    const QQmlJSMetaMethod *self) {
  return new QList<QQmlJSMetaParameter>(self->parameters());
}

//  std::pair<QList<QQmlJSMetaParameter>::iterator,
//      QList<QQmlJSMetaParameter>::iterator>
//      QQmlJSMetaMethod::mutableParametersRange()
extern "C" Q_DECL_EXPORT
std::pair<QList<QQmlJSMetaParameter>::iterator, QList<QQmlJSMetaParameter>::iterator> *ritual_ZN16QQmlJSMetaMethod22mutableParametersRangeEv(
    QQmlJSMetaMethod *self) {
  return new std::pair<QList<QQmlJSMetaParameter>::iterator, QList<QQmlJSMetaParameter>::iterator>(
      self->mutableParametersRange());
}

//  QStringList QQmlJSMetaMethod::parameterNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK16QQmlJSMetaMethod14parameterNamesEv(
    const QQmlJSMetaMethod *self) {
  return new QList<QString>(self->parameterNames());
}

//  void QQmlJSMetaMethod::setParameters(const QList<QQmlJSMetaParameter>
//      &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod13setParametersERK5QListI19QQmlJSMetaParameterE(
    QQmlJSMetaMethod *self,
    const QList<QQmlJSMetaParameter> *parameters) {
  self->setParameters(*parameters);
}

//  void QQmlJSMetaMethod::addParameter(const QQmlJSMetaParameter &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod12addParameterERK19QQmlJSMetaParameter(
    QQmlJSMetaMethod *self,
    const QQmlJSMetaParameter *p) {
  self->addParameter(*p);
}

//  QQmlJSMetaMethodType QQmlJSMetaMethod::methodType() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethodType ritual_ZNK16QQmlJSMetaMethod10methodTypeEv(
    const QQmlJSMetaMethod *self) {
  return self->methodType();
}

//  void QQmlJSMetaMethod::setMethodType(MethodType methodType)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod13setMethodTypeEN6QQmlSA10MethodTypeE(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::MethodType methodType) {
  self->setMethodType(methodType);
}

//  Access QQmlJSMetaMethod::access() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::Access ritual_ZNK16QQmlJSMetaMethod6accessEv(
    const QQmlJSMetaMethod *self) {
  return self->access();
}

//  int QQmlJSMetaMethod::revision() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlJSMetaMethod8revisionEv(const QQmlJSMetaMethod *self) {
  return self->revision();
}

//  void QQmlJSMetaMethod::setRevision(int r)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod11setRevisionEi(
    QQmlJSMetaMethod *self,
    int r) {
  self->setRevision(r);
}

//  bool QQmlJSMetaMethod::isCloned() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod8isClonedEv(const QQmlJSMetaMethod *self) {
  return self->isCloned();
}

//  void QQmlJSMetaMethod::setIsCloned(bool isCloned)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod11setIsClonedEb(
    QQmlJSMetaMethod *self,
    bool isCloned) {
  self->setIsCloned(isCloned);
}

//  bool QQmlJSMetaMethod::isConstructor() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod13isConstructorEv(
    const QQmlJSMetaMethod *self) {
  return self->isConstructor();
}

//  void QQmlJSMetaMethod::setIsConstructor(bool isConstructor)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod16setIsConstructorEb(
    QQmlJSMetaMethod *self,
    bool isConstructor) {
  self->setIsConstructor(isConstructor);
}

//  bool QQmlJSMetaMethod::isJavaScriptFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod20isJavaScriptFunctionEv(
    const QQmlJSMetaMethod *self) {
  return self->isJavaScriptFunction();
}

//  void QQmlJSMetaMethod::setIsJavaScriptFunction(bool isJavaScriptFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod23setIsJavaScriptFunctionEb(
    QQmlJSMetaMethod *self,
    bool isJavaScriptFunction) {
  self->setIsJavaScriptFunction(isJavaScriptFunction);
}

//  bool QQmlJSMetaMethod::isImplicitQmlPropertyChangeSignal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod33isImplicitQmlPropertyChangeSignalEv(
    const QQmlJSMetaMethod *self) {
  return self->isImplicitQmlPropertyChangeSignal();
}

//  void QQmlJSMetaMethod::setIsImplicitQmlPropertyChangeSignal(bool
//      isPropertyChangeSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod36setIsImplicitQmlPropertyChangeSignalEb(
    QQmlJSMetaMethod *self,
    bool isPropertyChangeSignal) {
  self->setIsImplicitQmlPropertyChangeSignal(isPropertyChangeSignal);
}

//  bool QQmlJSMetaMethod::isConst() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod7isConstEv(const QQmlJSMetaMethod *self) {
  return self->isConst();
}

//  void QQmlJSMetaMethod::setIsConst(bool isConst)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod10setIsConstEb(
    QQmlJSMetaMethod *self,
    bool isConst) {
  self->setIsConst(isConst);
}

//  bool QQmlJSMetaMethod::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QQmlJSMetaMethod7isValidEv(const QQmlJSMetaMethod *self) {
  return self->isValid();
}

//  const QList<QQmlJSAnnotation> &QQmlJSMetaMethod::annotations() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_ZNK16QQmlJSMetaMethod11annotationsEv(
    const QQmlJSMetaMethod *self) {
  return new QList<QQmlJSAnnotation>(self->annotations());
}

//  void QQmlJSMetaMethod::setAnnotations(QList<QQmlJSAnnotation>
//      annotations)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod14setAnnotationsE5QListI16QQmlJSAnnotationE(
    QQmlJSMetaMethod *self,
    const QList<QQmlJSAnnotation> *annotations) {
  self->setAnnotations(*annotations);
}

//  void QQmlJSMetaMethod::setJsFunctionIndex(RelativeFunctionIndex index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod18setJsFunctionIndexENS_21RelativeFunctionIndexE(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex index) {
  self->setJsFunctionIndex(index);
}

//  RelativeFunctionIndex QQmlJSMetaMethod::jsFunctionIndex() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_ZNK16QQmlJSMetaMethod15jsFunctionIndexEv(
    const QQmlJSMetaMethod *self) {
  return self->jsFunctionIndex();
}

//  void QQmlJSMetaMethod::setConstructorIndex(RelativeFunctionIndex index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod19setConstructorIndexENS_21RelativeFunctionIndexE(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex index) {
  self->setConstructorIndex(index);
}

//  RelativeFunctionIndex QQmlJSMetaMethod::constructorIndex() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_ZNK16QQmlJSMetaMethod16constructorIndexEv(
    const QQmlJSMetaMethod *self) {
  return self->constructorIndex();
}

//  void QQmlJSMetaMethod::setMethodIndex(RelativeFunctionIndex index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod14setMethodIndexENS_21RelativeFunctionIndexE(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex index) {
  self->setMethodIndex(index);
}

//  RelativeFunctionIndex QQmlJSMetaMethod::methodIndex() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_ZNK16QQmlJSMetaMethod11methodIndexEv(
    const QQmlJSMetaMethod *self) {
  return self->methodIndex();
}

//  void QQmlJSMetaMethod::setOtherMethodIndex(RelativeFunctionIndex index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethod19setOtherMethodIndexENS_21RelativeFunctionIndexE(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex index) {
  self->setOtherMethodIndex(index);
}

//  RelativeFunctionIndex QQmlJSMetaMethod::otherMethodIndex() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_ZNK16QQmlJSMetaMethod16otherMethodIndexEv(
    const QQmlJSMetaMethod *self) {
  return self->otherMethodIndex();
}

//  QQmlJSMetaMethod::~QQmlJSMetaMethod()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlJSMetaMethodD1Ev(QQmlJSMetaMethod *self) {
  delete self;
}

//  QList<QQmlJSMetaMethod>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod> *ritual_list_make_QQmlJSMetaMethod() {
  return new QList<QQmlJSMetaMethod>();
}

//  void QList<QQmlJSMetaMethod>::append(const QQmlJSMetaMethod &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSMetaMethod(
    QList<QQmlJSMetaMethod> *self,
    const QQmlJSMetaMethod *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSMetaMethod>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSMetaMethod(
    const QList<QQmlJSMetaMethod> *self) {
  return self->size();
}

//  const QQmlJSMetaMethod &QList<QQmlJSMetaMethod>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_list_at_QQmlJSMetaMethod(
    const QList<QQmlJSMetaMethod> *self,
    long long index) {
  return new QQmlJSMetaMethod(self->at(index));
}

//  QList<QQmlJSMetaMethod>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSMetaMethod(QList<QQmlJSMetaMethod> *self) {
  delete self;
}

//  QHash<QString, QQmlJSMetaMethod>: QHash<QString, QQmlJSMetaMethod>()
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaMethod> *ritual_map_make_QHash_QString_QQmlJSMetaMethod() {
  return new QHash<QString, QQmlJSMetaMethod>();
}

//  QHash<QString, QQmlJSMetaMethod>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QQmlJSMetaMethod(
    QHash<QString, QQmlJSMetaMethod> *self,
    const QString *key,
    const QQmlJSMetaMethod *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QQmlJSMetaMethod>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QQmlJSMetaMethod(
    const QHash<QString, QQmlJSMetaMethod> *self) {
  return self->size();
}

//  QHash<QString, QQmlJSMetaMethod>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QQmlJSMetaMethod(
    const QHash<QString, QQmlJSMetaMethod> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QQmlJSMetaMethod>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_map_value_QHash_QString_QQmlJSMetaMethod(
    const QHash<QString, QQmlJSMetaMethod> *self,
    long long index) {
  return new QQmlJSMetaMethod(*std::next(self->constBegin(), index));
}

//  QHash<QString, QQmlJSMetaMethod>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QQmlJSMetaMethod(
    const QHash<QString, QQmlJSMetaMethod> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QQmlJSMetaMethod>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_map_get_QHash_QString_QQmlJSMetaMethod(
    const QHash<QString, QQmlJSMetaMethod> *self,
    const QString *key) {
  return new QQmlJSMetaMethod(self->value(*key));
}

//  QHash<QString, QQmlJSMetaMethod>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QQmlJSMetaMethod(
    QHash<QString, QQmlJSMetaMethod> *self) {
  delete self;
}

//  a QSharedPointer<const QQmlJSScope> a ritual of QQmlJSMetaMethod gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaMethod__QSharedPointer_const_QQmlJSScope(
    QSharedPointer<const QQmlJSScope> *self) {
  delete self;
}

//  a std::pair<QList<QQmlJSMetaParameter>::iterator,
//      QList<QQmlJSMetaParameter>::iterator> a ritual of QQmlJSMetaMethod
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaMethod__std_pair_QList_QQmlJSMetaParameter_iterator_QList_QQmlJSMetaParameter_iterator(
    std::pair<QList<QQmlJSMetaParameter>::iterator, QList<QQmlJSMetaParameter>::iterator> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSMetaMethod::QQmlJSMetaMethod(const QQmlJSMetaMethod &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_ZN16QQmlJSMetaMethodC1ERKS_(
    const QQmlJSMetaMethod *other) {
  return new QQmlJSMetaMethod(*other);
}

//  reads the data member QString QQmlJSMetaMethod::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QQmlJSMetaMethod6m_name(QQmlJSMetaMethod *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlJSMetaMethod::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod6m_name(
    QQmlJSMetaMethod *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSMetaMethod::m_sourceLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_16QQmlJSMetaMethod16m_sourceLocation(
    QQmlJSMetaMethod *self) {
  return &self->m_sourceLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSMetaMethod::m_sourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod16m_sourceLocation(
    QQmlJSMetaMethod *self,
    const QQmlJS::SourceLocation *value) {
  self->m_sourceLocation = *value;
}

//  reads the data member QQmlJSMetaReturnType QQmlJSMetaMethod::m_returnType
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter *ritual_get_16QQmlJSMetaMethod12m_returnType(
    QQmlJSMetaMethod *self) {
  return &self->m_returnType;
}

//  writes the data member QQmlJSMetaReturnType
//      QQmlJSMetaMethod::m_returnType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod12m_returnType(
    QQmlJSMetaMethod *self,
    const QQmlJSMetaParameter *value) {
  self->m_returnType = *value;
}

//  reads the data member QList<QQmlJSMetaParameter>
//      QQmlJSMetaMethod::m_parameters
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaParameter> *ritual_get_16QQmlJSMetaMethod12m_parameters(
    QQmlJSMetaMethod *self) {
  return &self->m_parameters;
}

//  writes the data member QList<QQmlJSMetaParameter>
//      QQmlJSMetaMethod::m_parameters
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod12m_parameters(
    QQmlJSMetaMethod *self,
    const QList<QQmlJSMetaParameter> *value) {
  self->m_parameters = *value;
}

//  reads the data member QList<QQmlJSAnnotation>
//      QQmlJSMetaMethod::m_annotations
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_get_16QQmlJSMetaMethod13m_annotations(
    QQmlJSMetaMethod *self) {
  return &self->m_annotations;
}

//  writes the data member QList<QQmlJSAnnotation>
//      QQmlJSMetaMethod::m_annotations
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod13m_annotations(
    QQmlJSMetaMethod *self,
    const QList<QQmlJSAnnotation> *value) {
  self->m_annotations = *value;
}

//  reads the data member MethodType QQmlJSMetaMethod::m_methodType
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::MethodType ritual_get_16QQmlJSMetaMethod12m_methodType(
    QQmlJSMetaMethod *self) {
  return self->m_methodType;
}

//  writes the data member MethodType QQmlJSMetaMethod::m_methodType
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod12m_methodType(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::MethodType value) {
  self->m_methodType = value;
}

//  reads the data member Access QQmlJSMetaMethod::m_methodAccess
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::Access ritual_get_16QQmlJSMetaMethod14m_methodAccess(
    QQmlJSMetaMethod *self) {
  return self->m_methodAccess;
}

//  writes the data member Access QQmlJSMetaMethod::m_methodAccess
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod14m_methodAccess(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::Access value) {
  self->m_methodAccess = value;
}

//  reads the data member int QQmlJSMetaMethod::m_revision
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlJSMetaMethod10m_revision(QQmlJSMetaMethod *self) {
  return self->m_revision;
}

//  writes the data member int QQmlJSMetaMethod::m_revision
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod10m_revision(
    QQmlJSMetaMethod *self,
    int value) {
  self->m_revision = value;
}

//  reads the data member RelativeFunctionIndex
//      QQmlJSMetaMethod::m_relativeFunctionIndex
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_get_16QQmlJSMetaMethod23m_relativeFunctionIndex(
    QQmlJSMetaMethod *self) {
  return self->m_relativeFunctionIndex;
}

//  writes the data member RelativeFunctionIndex
//      QQmlJSMetaMethod::m_relativeFunctionIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod23m_relativeFunctionIndex(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex value) {
  self->m_relativeFunctionIndex = value;
}

//  reads the data member RelativeFunctionIndex
//      QQmlJSMetaMethod::m_otherFunctionIndex
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::RelativeFunctionIndex ritual_get_16QQmlJSMetaMethod20m_otherFunctionIndex(
    QQmlJSMetaMethod *self) {
  return self->m_otherFunctionIndex;
}

//  writes the data member RelativeFunctionIndex
//      QQmlJSMetaMethod::m_otherFunctionIndex
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod20m_otherFunctionIndex(
    QQmlJSMetaMethod *self,
    QQmlJSMetaMethod::RelativeFunctionIndex value) {
  self->m_otherFunctionIndex = value;
}

//  reads the data member bool QQmlJSMetaMethod::m_isCloned
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlJSMetaMethod10m_isCloned(QQmlJSMetaMethod *self) {
  return self->m_isCloned;
}

//  writes the data member bool QQmlJSMetaMethod::m_isCloned
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod10m_isCloned(
    QQmlJSMetaMethod *self,
    bool value) {
  self->m_isCloned = value;
}

//  reads the data member bool QQmlJSMetaMethod::m_isConstructor
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlJSMetaMethod15m_isConstructor(QQmlJSMetaMethod *self) {
  return self->m_isConstructor;
}

//  writes the data member bool QQmlJSMetaMethod::m_isConstructor
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod15m_isConstructor(
    QQmlJSMetaMethod *self,
    bool value) {
  self->m_isConstructor = value;
}

//  reads the data member bool QQmlJSMetaMethod::m_isJavaScriptFunction
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlJSMetaMethod22m_isJavaScriptFunction(
    QQmlJSMetaMethod *self) {
  return self->m_isJavaScriptFunction;
}

//  writes the data member bool QQmlJSMetaMethod::m_isJavaScriptFunction
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod22m_isJavaScriptFunction(
    QQmlJSMetaMethod *self,
    bool value) {
  self->m_isJavaScriptFunction = value;
}

//  reads the data member bool
//      QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlJSMetaMethod35m_isImplicitQmlPropertyChangeSignal(
    QQmlJSMetaMethod *self) {
  return self->m_isImplicitQmlPropertyChangeSignal;
}

//  writes the data member bool
//      QQmlJSMetaMethod::m_isImplicitQmlPropertyChangeSignal
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod35m_isImplicitQmlPropertyChangeSignal(
    QQmlJSMetaMethod *self,
    bool value) {
  self->m_isImplicitQmlPropertyChangeSignal = value;
}

//  reads the data member bool QQmlJSMetaMethod::m_isConst
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlJSMetaMethod9m_isConst(QQmlJSMetaMethod *self) {
  return self->m_isConst;
}

//  writes the data member bool QQmlJSMetaMethod::m_isConst
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlJSMetaMethod9m_isConst(
    QQmlJSMetaMethod *self,
    bool value) {
  self->m_isConst = value;
}

//  QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *ritual_list_make_QQmlJSMetaMethod__AbsoluteFunctionIndex() {
  return new QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>();
}

//  void QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>::append(const
//      QQmlJSMetaMethod::AbsoluteFunctionIndex &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSMetaMethod__AbsoluteFunctionIndex(
    QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *self,
    QQmlJSMetaMethod::AbsoluteFunctionIndex element) {
  self->append(element);
}

//  qsizetype QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSMetaMethod__AbsoluteFunctionIndex(
    const QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *self) {
  return self->size();
}

//  const QQmlJSMetaMethod::AbsoluteFunctionIndex
//      &QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::AbsoluteFunctionIndex ritual_list_at_QQmlJSMetaMethod__AbsoluteFunctionIndex(
    const QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSMetaMethod__AbsoluteFunctionIndex(
    QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QMultiHash<QString, QQmlJSMetaMethod>: QMultiHash<QString,
//      QQmlJSMetaMethod>()
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlJSMetaMethod> *ritual_map_make_QMultiHash_QString_QQmlJSMetaMethod() {
  return new QMultiHash<QString, QQmlJSMetaMethod>();
}

//  QMultiHash<QString, QQmlJSMetaMethod>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMultiHash_QString_QQmlJSMetaMethod(
    QMultiHash<QString, QQmlJSMetaMethod> *self,
    const QString *key,
    const QQmlJSMetaMethod *value) {
  self->insert(*key, *value);
}

//  QMultiHash<QString, QQmlJSMetaMethod>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMultiHash_QString_QQmlJSMetaMethod(
    const QMultiHash<QString, QQmlJSMetaMethod> *self) {
  return self->size();
}

//  QMultiHash<QString, QQmlJSMetaMethod>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMultiHash_QString_QQmlJSMetaMethod(
    const QMultiHash<QString, QQmlJSMetaMethod> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMultiHash<QString, QQmlJSMetaMethod>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_map_value_QMultiHash_QString_QQmlJSMetaMethod(
    const QMultiHash<QString, QQmlJSMetaMethod> *self,
    long long index) {
  return new QQmlJSMetaMethod(*std::next(self->constBegin(), index));
}

//  QMultiHash<QString, QQmlJSMetaMethod>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMultiHash_QString_QQmlJSMetaMethod(
    const QMultiHash<QString, QQmlJSMetaMethod> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMultiHash<QString, QQmlJSMetaMethod>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod *ritual_map_get_QMultiHash_QString_QQmlJSMetaMethod(
    const QMultiHash<QString, QQmlJSMetaMethod> *self,
    const QString *key) {
  return new QQmlJSMetaMethod(self->value(*key));
}

//  QMultiHash<QString, QQmlJSMetaMethod>: ~QMultiHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMultiHash_QString_QQmlJSMetaMethod(
    QMultiHash<QString, QQmlJSMetaMethod> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSMetaMethod__AbsoluteFunctionIndex() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>>());
}

//  the QMetaSequence of QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSMetaMethod__AbsoluteFunctionIndex() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>>());
}
