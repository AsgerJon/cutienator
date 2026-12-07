//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost, save
//  'ritual_cute_pass_manager_bindings_count',
//  'ritual_cute_pass_manager_bindings_take', written by hand on 2026-12-06
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtQmlCompiler/qqmlsa.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#include <QtQmlCompiler/qqmljsloggingutils.h>
#include <memory>
#include <QtCore/QAnyStringView>
#include <unordered_map>

//  PassManagerPrivate *QQmlSA::PassManager::d_func()
extern "C" Q_DECL_EXPORT
QQmlSA::PassManagerPrivate *ritual_ZN6QQmlSA11PassManager6d_funcEv(
    QQmlSA::PassManager *self) {
  return self->d_func();
}

//  const PassManagerPrivate *QQmlSA::PassManager::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlSA::PassManagerPrivate *ritual_ZNK6QQmlSA11PassManager6d_funcEv(
    const QQmlSA::PassManager *self) {
  return self->d_func();
}

//  bool
//      QQmlSA::PassManager::registerPropertyPass(std::shared_ptr<PropertyPas
//      s> pass, QAnyStringView moduleName, QAnyStringView typeName,
//      QAnyStringView propertyName, bool allowInheritance)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlSA11PassManager20registerPropertyPassESt10shared_ptrINS_12PropertyPassEE14QAnyStringViewS4_S4_b(
    QQmlSA::PassManager *self,
    const std::shared_ptr<QQmlSA::PropertyPass> *pass,
    const QString *moduleName,
    const QString *typeName,
    const QString *propertyName,
    bool allowInheritance) {
  return self->registerPropertyPass(
      *pass,
      QAnyStringView(*moduleName),
      QAnyStringView(*typeName),
      QAnyStringView(*propertyName),
      allowInheritance);
}

//  void QQmlSA::PassManager::analyze(const Element &root)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11PassManager7analyzeERKNS_7ElementE(
    QQmlSA::PassManager *self,
    const QQmlSA::Element *root) {
  self->analyze(*root);
}

//  bool QQmlSA::PassManager::hasImportedModule(QAnyStringView name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlSA11PassManager17hasImportedModuleE14QAnyStringView(
    const QQmlSA::PassManager *self,
    const QString *name) {
  return self->hasImportedModule(QAnyStringView(*name));
}

//  bool QQmlSA::PassManager::isCategoryEnabled(LoggerWarningId category)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QQmlSA11PassManager17isCategoryEnabledENS_15LoggerWarningIdE(
    const QQmlSA::PassManager *self,
    const QQmlSA::LoggerWarningId *category) {
  return self->isCategoryEnabled(*category);
}

//  std::unordered_map<quint32, Binding>
//      QQmlSA::PassManager::bindingsByLocation() const
extern "C" Q_DECL_EXPORT
std::unordered_map<quint32, QQmlSA::Binding> *ritual_ZNK6QQmlSA11PassManager18bindingsByLocationEv(
    const QQmlSA::PassManager *self) {
  return new std::unordered_map<quint32, QQmlSA::Binding>(
      self->bindingsByLocation());
}

//  QQmlSA::PassManager::PassManager()
extern "C" Q_DECL_EXPORT
QQmlSA::PassManager *ritual_ZN6QQmlSA11PassManagerC1Ev() {
  return new QQmlSA::PassManager();
}

//  QQmlSA::PassManager::~PassManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11PassManagerD1Ev(QQmlSA::PassManager *self) {
  delete self;
}

//  a std::unordered_map<quint32, QQmlSA::Binding> a ritual of
//      QQmlSA::PassManager gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSA_PassManager__std_unordered_map_quint32_QQmlSA_Binding(
    std::unordered_map<quint32, QQmlSA::Binding> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void
//      QQmlSA::PassManager::registerElementPass(std::unique_ptr<ElementPass>
//      pass)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA11PassManager19registerElementPassESt10unique_ptrINS_11ElementPassESt14default_deleteIS2_EE(
    QQmlSA::PassManager *self,
    QQmlSA::ElementPass *pass) {
  self->registerElementPass(std::unique_ptr<QQmlSA::ElementPass>(pass));
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (get)
extern "C" Q_DECL_EXPORT
QQmlSA::PropertyPass *ritual_get_QQmlSA_PassManager__ssp_QQmlSA_PropertyPass(
    std::shared_ptr<QQmlSA::PropertyPass> *self) {
  return self->get();
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QQmlSA::PropertyPass> *ritual_share_QQmlSA_PassManager__ssp_QQmlSA_PropertyPass(
    QQmlSA::PropertyPass *self) {
  return new std::shared_ptr<QQmlSA::PropertyPass>(self);
}

//  a std::shared_ptr<QQmlSA::PropertyPass> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlSA_PassManager__ssp_QQmlSA_PropertyPass(
    std::shared_ptr<QQmlSA::PropertyPass> *self) {
  delete self;
}

//  How many bindings a std::unordered_map<quint32, Binding> Python holds
//  has, written by hand on 2026-12-06 for
//  'QQmlSA.PassManager.bindingsByLocation'. Python holds the map the
//  ritual of 'bindingsByLocation' made, asks its size here, and makes room
//  for that many entries before 'ritual_cute_pass_manager_bindings_take'.
extern "C" Q_DECL_EXPORT
qsizetype ritual_cute_pass_manager_bindings_count(
    const std::unordered_map<quint32, QQmlSA::Binding> *self) {
  return qsizetype(self->size());
}

//  The entries of a std::unordered_map<quint32, Binding> Python holds,
//  written by hand on 2026-12-06 for
//  'QQmlSA.PassManager.bindingsByLocation': each key, the offset of a
//  binding in the file, goes to 'keys', and a copy of its binding, made
//  here for Python to own, to 'bindings', both arrays of the length
//  'ritual_cute_pass_manager_bindings_count' gave. The map stays as it is;
//  Python drops it afterwards, by the drop ritual of the map above.
extern "C" Q_DECL_EXPORT
void ritual_cute_pass_manager_bindings_take(
    const std::unordered_map<quint32, QQmlSA::Binding> *self,
    quint32 *keys,
    QQmlSA::Binding **bindings) {
  qsizetype index = 0;
  for (const auto &entry : *self) {
    keys[index] = entry.first;
    bindings[index] = new QQmlSA::Binding(entry.second);
    ++index;
  }
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::PassManager, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_PassManager() {
  return new QMetaType(QMetaType::fromType<QQmlSA::PassManager>());
}
