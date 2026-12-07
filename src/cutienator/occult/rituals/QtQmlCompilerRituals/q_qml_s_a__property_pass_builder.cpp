//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmlsa_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmlsa_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>

//  QQmlSA::PropertyPassBuilder::PropertyPassBuilder(PassManager
//      *passManager)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassBuilder *ritual_ZN6QQmlSA19PropertyPassBuilderC1EPNS_11PassManagerE(
    QQmlSA::PassManager *passManager) {
  return new QQmlSA::PropertyPassBuilder(passManager);
}

//  QQmlSA::PropertyPassBuilder::~PropertyPassBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA19PropertyPassBuilderD1Ev(
    QQmlSA::PropertyPassBuilder *self) {
  delete self;
}

//  PropertyPassBuilder &QQmlSA::PropertyPassBuilder::withOnBinding(GenericPr
//      opertyPass::OnBinding onBinding)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassBuilder *ritual_ZN6QQmlSA19PropertyPassBuilder13withOnBindingEPFvPNS_12PropertyPassERKNS_7ElementERK7QStringRKNS_7BindingES5_S5_E(
    QQmlSA::PropertyPassBuilder *self,
    void *onBinding) {
  return &(
      self->withOnBinding(
          reinterpret_cast<QQmlSA::GenericPropertyPass::OnBinding>(onBinding)));
}

//  PropertyPassBuilder
//      &QQmlSA::PropertyPassBuilder::withOnRead(GenericPropertyPass::OnRead
//      onRead)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassBuilder *ritual_ZN6QQmlSA19PropertyPassBuilder10withOnReadEPFvPNS_12PropertyPassERKNS_7ElementERK7QStringS5_NS_14SourceLocationEE(
    QQmlSA::PropertyPassBuilder *self,
    void *onRead) {
  return &(
      self->withOnRead(
          reinterpret_cast<QQmlSA::GenericPropertyPass::OnRead>(onRead)));
}

//  PropertyPassBuilder
//      &QQmlSA::PropertyPassBuilder::withOnCall(GenericPropertyPass::OnCall
//      onCall)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassBuilder *ritual_ZN6QQmlSA19PropertyPassBuilder10withOnCallEPFvPNS_12PropertyPassERKNS_7ElementERK7QStringS5_NS_14SourceLocationEE(
    QQmlSA::PropertyPassBuilder *self,
    void *onCall) {
  return &(
      self->withOnCall(
          reinterpret_cast<QQmlSA::GenericPropertyPass::OnCall>(onCall)));
}

//  PropertyPassBuilder
//      &QQmlSA::PropertyPassBuilder::withOnWrite(GenericPropertyPass::OnWrit
//      e onWrite)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPassBuilder *ritual_ZN6QQmlSA19PropertyPassBuilder11withOnWriteEPFvPNS_12PropertyPassERKNS_7ElementERK7QStringS5_S5_NS_14SourceLocationEE(
    QQmlSA::PropertyPassBuilder *self,
    void *onWrite) {
  return &(
      self->withOnWrite(
          reinterpret_cast<QQmlSA::GenericPropertyPass::OnWrite>(onWrite)));
}

//  void QQmlSA::PropertyPassBuilder::registerOn(QAnyStringView module,
//      QAnyStringView type, QAnyStringView property)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA19PropertyPassBuilder10registerOnE14QAnyStringViewS1_S1_(
    QQmlSA::PropertyPassBuilder *self,
    const QString *module,
    const QString *type,
    const QString *property) {
  self->registerOn(
      QAnyStringView(*module),
      QAnyStringView(*type),
      QAnyStringView(*property));
}

//  void QQmlSA::PropertyPassBuilder::registerOnBuiltin(QAnyStringView type,
//      QAnyStringView property)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA19PropertyPassBuilder17registerOnBuiltinE14QAnyStringViewS1_(
    QQmlSA::PropertyPassBuilder *self,
    const QString *type,
    const QString *property) {
  self->registerOnBuiltin(QAnyStringView(*type), QAnyStringView(*property));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member PassManager *
//      QQmlSA::PropertyPassBuilder::m_passManager
extern "C" Q_DECL_EXPORT
QQmlSA::PassManager *ritual_get_6QQmlSA19PropertyPassBuilder13m_passManager(
    QQmlSA::PropertyPassBuilder *self) {
  return self->m_passManager;
}

//  writes the data member PassManager *
//      QQmlSA::PropertyPassBuilder::m_passManager
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlSA19PropertyPassBuilder13m_passManager(
    QQmlSA::PropertyPassBuilder *self,
    QQmlSA::PassManager *value) {
  self->m_passManager = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::PropertyPassBuilder, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_PropertyPassBuilder() {
  return new QMetaType(QMetaType::fromType<QQmlSA::PropertyPassBuilder>());
}
