//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  'GenericPassPrivate' written in full as 'QQmlSA::GenericPassPrivate'
//  in the two 'd_func' rituals, as the compiler did not find the name
//  without its namespace. Kept as it is when the generator runs again.
#include <QtQmlCompiler/qqmlsa.h>

//  QQmlSA::GenericPassPrivate *QQmlSA::GenericPass::d_func()
extern "C" Q_DECL_EXPORT
QQmlSA::GenericPassPrivate *ritual_ZN6QQmlSA11GenericPass6d_funcEv(
    QQmlSA::GenericPass *self) {
  return self->d_func();
}

//  const QQmlSA::GenericPassPrivate *QQmlSA::GenericPass::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlSA::GenericPassPrivate *ritual_ZNK6QQmlSA11GenericPass6d_funcEv(
    const QQmlSA::GenericPass *self) {
  return self->d_func();
}

//  QQmlSA::GenericPass::~GenericPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11GenericPassD1Ev(QQmlSA::GenericPass *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtQmlCompiler/qqmljsloggingutils.h>
#include <QtQmlCompiler/qqmlsasourcelocation.h>

//  QQmlSA::GenericPass::GenericPass(PassManager *manager)
extern "C" Q_DECL_EXPORT
QQmlSA::GenericPass *ritual_ZN6QQmlSA11GenericPassC1EPNS_11PassManagerE(
    QQmlSA::PassManager *manager) {
  return new QQmlSA::GenericPass(manager);
}

//  void QQmlSA::GenericPass::emitWarning(QAnyStringView diagnostic,
//      LoggerWarningId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11GenericPass11emitWarningE14QAnyStringViewNS_15LoggerWarningIdE(
    QQmlSA::GenericPass *self,
    const QString *diagnostic,
    const QQmlSA::LoggerWarningId *id) {
  self->emitWarning(QAnyStringView(*diagnostic), *id);
}

//  void QQmlSA::GenericPass::emitWarning(QAnyStringView diagnostic,
//      LoggerWarningId id, QQmlSA::SourceLocation srcLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11GenericPass11emitWarningE14QAnyStringViewNS_15LoggerWarningIdENS_14SourceLocationE(
    QQmlSA::GenericPass *self,
    const QString *diagnostic,
    const QQmlSA::LoggerWarningId *id,
    const QQmlSA::SourceLocation *srcLocation) {
  self->emitWarning(QAnyStringView(*diagnostic), *id, *srcLocation);
}

//  void QQmlSA::GenericPass::emitWarning(QAnyStringView diagnostic,
//      LoggerWarningId id, QQmlSA::SourceLocation srcLocation, const
//      QQmlSA::FixSuggestion &fix)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11GenericPass11emitWarningE14QAnyStringViewNS_15LoggerWarningIdENS_14SourceLocationERKNS_13FixSuggestionE(
    QQmlSA::GenericPass *self,
    const QString *diagnostic,
    const QQmlSA::LoggerWarningId *id,
    const QQmlSA::SourceLocation *srcLocation,
    const QQmlSA::FixSuggestion *fix) {
  self->emitWarning(QAnyStringView(*diagnostic), *id, *srcLocation, *fix);
}

//  Element QQmlSA::GenericPass::resolveTypeInFileScope(QAnyStringView
//      typeName)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass22resolveTypeInFileScopeE14QAnyStringView(
    QQmlSA::GenericPass *self,
    const QString *typeName) {
  return new QQmlSA::Element(
      self->resolveTypeInFileScope(
          QAnyStringView(*typeName)));
}

//  Element QQmlSA::GenericPass::resolveAttachedInFileScope(QAnyStringView
//      typeName)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass26resolveAttachedInFileScopeE14QAnyStringView(
    QQmlSA::GenericPass *self,
    const QString *typeName) {
  return new QQmlSA::Element(
      self->resolveAttachedInFileScope(
          QAnyStringView(*typeName)));
}

//  Element QQmlSA::GenericPass::resolveType(QAnyStringView moduleName,
//      QAnyStringView typeName)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass11resolveTypeE14QAnyStringViewS1_(
    QQmlSA::GenericPass *self,
    const QString *moduleName,
    const QString *typeName) {
  return new QQmlSA::Element(
      self->resolveType(
          QAnyStringView(*moduleName),
          QAnyStringView(*typeName)));
}

//  Element QQmlSA::GenericPass::resolveBuiltinType(QAnyStringView typeName)
//      const
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZNK6QQmlSA11GenericPass18resolveBuiltinTypeE14QAnyStringView(
    const QQmlSA::GenericPass *self,
    const QString *typeName) {
  return new QQmlSA::Element(
      self->resolveBuiltinType(
          QAnyStringView(*typeName)));
}

//  Element QQmlSA::GenericPass::resolveAttached(QAnyStringView moduleName,
//      QAnyStringView typeName)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass15resolveAttachedE14QAnyStringViewS1_(
    QQmlSA::GenericPass *self,
    const QString *moduleName,
    const QString *typeName) {
  return new QQmlSA::Element(
      self->resolveAttached(
          QAnyStringView(*moduleName),
          QAnyStringView(*typeName)));
}

//  Element QQmlSA::GenericPass::resolveLiteralType(const Binding &binding)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass18resolveLiteralTypeERKNS_7BindingE(
    QQmlSA::GenericPass *self,
    const QQmlSA::Binding *binding) {
  return new QQmlSA::Element(self->resolveLiteralType(*binding));
}

//  Element QQmlSA::GenericPass::resolveIdToElement(QAnyStringView id, const
//      Element &context)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN6QQmlSA11GenericPass18resolveIdToElementE14QAnyStringViewRKNS_7ElementE(
    QQmlSA::GenericPass *self,
    const QString *id,
    const QQmlSA::Element *context) {
  return new QQmlSA::Element(
      self->resolveIdToElement(
          QAnyStringView(*id),
          *context));
}

//  QString QQmlSA::GenericPass::resolveElementToId(const Element &element,
//      const Element &context)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QQmlSA11GenericPass18resolveElementToIdERKNS_7ElementES3_(
    QQmlSA::GenericPass *self,
    const QQmlSA::Element *element,
    const QQmlSA::Element *context) {
  return new QString(self->resolveElementToId(*element, *context));
}

//  QString QQmlSA::GenericPass::sourceCode(QQmlSA::SourceLocation location)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QQmlSA11GenericPass10sourceCodeENS_14SourceLocationE(
    QQmlSA::GenericPass *self,
    const QQmlSA::SourceLocation *location) {
  return new QString(self->sourceCode(*location));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::GenericPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_GenericPass() {
  return new QMetaType(QMetaType::fromType<QQmlSA::GenericPass>());
}
