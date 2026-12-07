//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomUI::DomUI()
extern "C" Q_DECL_EXPORT
DomUI *ritual_ZN5DomUIC1Ev() {
  return new DomUI();
}

//  DomUI::~DomUI()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUID1Ev(DomUI *self) {
  delete self;
}

//  void DomUI::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI4readER16QXmlStreamReader(
    DomUI *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomUI::write(QXmlStreamWriter &writer, const QString &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK5DomUI5writeER16QXmlStreamWriterRK7QString(
    const DomUI *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomUI::hasAttributeVersion() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI19hasAttributeVersionEv(const DomUI *self) {
  return self->hasAttributeVersion();
}

//  QString DomUI::attributeVersion() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI16attributeVersionEv(const DomUI *self) {
  return new QString(self->attributeVersion());
}

//  void DomUI::setAttributeVersion(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI19setAttributeVersionERK7QString(
    DomUI *self,
    const QString *a) {
  self->setAttributeVersion(*a);
}

//  void DomUI::clearAttributeVersion()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21clearAttributeVersionEv(DomUI *self) {
  self->clearAttributeVersion();
}

//  bool DomUI::hasAttributeLanguage() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI20hasAttributeLanguageEv(const DomUI *self) {
  return self->hasAttributeLanguage();
}

//  QString DomUI::attributeLanguage() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI17attributeLanguageEv(const DomUI *self) {
  return new QString(self->attributeLanguage());
}

//  void DomUI::setAttributeLanguage(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI20setAttributeLanguageERK7QString(
    DomUI *self,
    const QString *a) {
  self->setAttributeLanguage(*a);
}

//  void DomUI::clearAttributeLanguage()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI22clearAttributeLanguageEv(DomUI *self) {
  self->clearAttributeLanguage();
}

//  bool DomUI::hasAttributeDisplayname() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI23hasAttributeDisplaynameEv(const DomUI *self) {
  return self->hasAttributeDisplayname();
}

//  QString DomUI::attributeDisplayname() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI20attributeDisplaynameEv(const DomUI *self) {
  return new QString(self->attributeDisplayname());
}

//  void DomUI::setAttributeDisplayname(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23setAttributeDisplaynameERK7QString(
    DomUI *self,
    const QString *a) {
  self->setAttributeDisplayname(*a);
}

//  void DomUI::clearAttributeDisplayname()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI25clearAttributeDisplaynameEv(DomUI *self) {
  self->clearAttributeDisplayname();
}

//  bool DomUI::hasAttributeIdbasedtr() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI21hasAttributeIdbasedtrEv(const DomUI *self) {
  return self->hasAttributeIdbasedtr();
}

//  bool DomUI::attributeIdbasedtr() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI18attributeIdbasedtrEv(const DomUI *self) {
  return self->attributeIdbasedtr();
}

//  void DomUI::setAttributeIdbasedtr(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21setAttributeIdbasedtrEb(DomUI *self, bool a) {
  self->setAttributeIdbasedtr(a);
}

//  void DomUI::clearAttributeIdbasedtr()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23clearAttributeIdbasedtrEv(DomUI *self) {
  self->clearAttributeIdbasedtr();
}

//  bool DomUI::hasAttributeLabel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI17hasAttributeLabelEv(const DomUI *self) {
  return self->hasAttributeLabel();
}

//  QString DomUI::attributeLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI14attributeLabelEv(const DomUI *self) {
  return new QString(self->attributeLabel());
}

//  void DomUI::setAttributeLabel(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI17setAttributeLabelERK7QString(
    DomUI *self,
    const QString *a) {
  self->setAttributeLabel(*a);
}

//  void DomUI::clearAttributeLabel()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI19clearAttributeLabelEv(DomUI *self) {
  self->clearAttributeLabel();
}

//  bool DomUI::hasAttributeConnectslotsbyname() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI30hasAttributeConnectslotsbynameEv(const DomUI *self) {
  return self->hasAttributeConnectslotsbyname();
}

//  bool DomUI::attributeConnectslotsbyname() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI27attributeConnectslotsbynameEv(const DomUI *self) {
  return self->attributeConnectslotsbyname();
}

//  void DomUI::setAttributeConnectslotsbyname(bool a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI30setAttributeConnectslotsbynameEb(DomUI *self, bool a) {
  self->setAttributeConnectslotsbyname(a);
}

//  void DomUI::clearAttributeConnectslotsbyname()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI32clearAttributeConnectslotsbynameEv(DomUI *self) {
  self->clearAttributeConnectslotsbyname();
}

//  bool DomUI::hasAttributeStdsetdef() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI21hasAttributeStdsetdefEv(const DomUI *self) {
  return self->hasAttributeStdsetdef();
}

//  int DomUI::attributeStdsetdef() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5DomUI18attributeStdsetdefEv(const DomUI *self) {
  return self->attributeStdsetdef();
}

//  void DomUI::setAttributeStdsetdef(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21setAttributeStdsetdefEi(DomUI *self, int a) {
  self->setAttributeStdsetdef(a);
}

//  void DomUI::clearAttributeStdsetdef()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23clearAttributeStdsetdefEv(DomUI *self) {
  self->clearAttributeStdsetdef();
}

//  bool DomUI::hasAttributeStdSetDef() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI21hasAttributeStdSetDefEv(const DomUI *self) {
  return self->hasAttributeStdSetDef();
}

//  int DomUI::attributeStdSetDef() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK5DomUI18attributeStdSetDefEv(const DomUI *self) {
  return self->attributeStdSetDef();
}

//  void DomUI::setAttributeStdSetDef(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21setAttributeStdSetDefEi(DomUI *self, int a) {
  self->setAttributeStdSetDef(a);
}

//  void DomUI::clearAttributeStdSetDef()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23clearAttributeStdSetDefEv(DomUI *self) {
  self->clearAttributeStdSetDef();
}

//  QString DomUI::elementAuthor() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI13elementAuthorEv(const DomUI *self) {
  return new QString(self->elementAuthor());
}

//  void DomUI::setElementAuthor(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI16setElementAuthorERK7QString(
    DomUI *self,
    const QString *a) {
  self->setElementAuthor(*a);
}

//  bool DomUI::hasElementAuthor() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI16hasElementAuthorEv(const DomUI *self) {
  return self->hasElementAuthor();
}

//  void DomUI::clearElementAuthor()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI18clearElementAuthorEv(DomUI *self) {
  self->clearElementAuthor();
}

//  QString DomUI::elementComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI14elementCommentEv(const DomUI *self) {
  return new QString(self->elementComment());
}

//  void DomUI::setElementComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI17setElementCommentERK7QString(
    DomUI *self,
    const QString *a) {
  self->setElementComment(*a);
}

//  bool DomUI::hasElementComment() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI17hasElementCommentEv(const DomUI *self) {
  return self->hasElementComment();
}

//  void DomUI::clearElementComment()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI19clearElementCommentEv(DomUI *self) {
  self->clearElementComment();
}

//  QString DomUI::elementExportMacro() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI18elementExportMacroEv(const DomUI *self) {
  return new QString(self->elementExportMacro());
}

//  void DomUI::setElementExportMacro(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21setElementExportMacroERK7QString(
    DomUI *self,
    const QString *a) {
  self->setElementExportMacro(*a);
}

//  bool DomUI::hasElementExportMacro() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI21hasElementExportMacroEv(const DomUI *self) {
  return self->hasElementExportMacro();
}

//  void DomUI::clearElementExportMacro()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23clearElementExportMacroEv(DomUI *self) {
  self->clearElementExportMacro();
}

//  QString DomUI::elementClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI12elementClassEv(const DomUI *self) {
  return new QString(self->elementClass());
}

//  void DomUI::setElementClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI15setElementClassERK7QString(
    DomUI *self,
    const QString *a) {
  self->setElementClass(*a);
}

//  bool DomUI::hasElementClass() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI15hasElementClassEv(const DomUI *self) {
  return self->hasElementClass();
}

//  void DomUI::clearElementClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI17clearElementClassEv(DomUI *self) {
  self->clearElementClass();
}

//  DomWidget *DomUI::elementWidget() const
extern "C" Q_DECL_EXPORT
DomWidget *ritual_ZNK5DomUI13elementWidgetEv(const DomUI *self) {
  return self->elementWidget();
}

//  DomWidget *DomUI::takeElementWidget()
extern "C" Q_DECL_EXPORT
DomWidget *ritual_ZN5DomUI17takeElementWidgetEv(DomUI *self) {
  return self->takeElementWidget();
}

//  void DomUI::setElementWidget(DomWidget *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI16setElementWidgetEP9DomWidget(
    DomUI *self,
    DomWidget *a) {
  self->setElementWidget(a);
}

//  bool DomUI::hasElementWidget() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI16hasElementWidgetEv(const DomUI *self) {
  return self->hasElementWidget();
}

//  void DomUI::clearElementWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI18clearElementWidgetEv(DomUI *self) {
  self->clearElementWidget();
}

//  DomLayoutDefault *DomUI::elementLayoutDefault() const
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_ZNK5DomUI20elementLayoutDefaultEv(
    const DomUI *self) {
  return self->elementLayoutDefault();
}

//  DomLayoutDefault *DomUI::takeElementLayoutDefault()
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_ZN5DomUI24takeElementLayoutDefaultEv(DomUI *self) {
  return self->takeElementLayoutDefault();
}

//  void DomUI::setElementLayoutDefault(DomLayoutDefault *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23setElementLayoutDefaultEP16DomLayoutDefault(
    DomUI *self,
    DomLayoutDefault *a) {
  self->setElementLayoutDefault(a);
}

//  bool DomUI::hasElementLayoutDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI23hasElementLayoutDefaultEv(const DomUI *self) {
  return self->hasElementLayoutDefault();
}

//  void DomUI::clearElementLayoutDefault()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI25clearElementLayoutDefaultEv(DomUI *self) {
  self->clearElementLayoutDefault();
}

//  DomLayoutFunction *DomUI::elementLayoutFunction() const
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_ZNK5DomUI21elementLayoutFunctionEv(
    const DomUI *self) {
  return self->elementLayoutFunction();
}

//  DomLayoutFunction *DomUI::takeElementLayoutFunction()
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_ZN5DomUI25takeElementLayoutFunctionEv(
    DomUI *self) {
  return self->takeElementLayoutFunction();
}

//  void DomUI::setElementLayoutFunction(DomLayoutFunction *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI24setElementLayoutFunctionEP17DomLayoutFunction(
    DomUI *self,
    DomLayoutFunction *a) {
  self->setElementLayoutFunction(a);
}

//  bool DomUI::hasElementLayoutFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI24hasElementLayoutFunctionEv(const DomUI *self) {
  return self->hasElementLayoutFunction();
}

//  void DomUI::clearElementLayoutFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI26clearElementLayoutFunctionEv(DomUI *self) {
  self->clearElementLayoutFunction();
}

//  QString DomUI::elementPixmapFunction() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK5DomUI21elementPixmapFunctionEv(const DomUI *self) {
  return new QString(self->elementPixmapFunction());
}

//  void DomUI::setElementPixmapFunction(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI24setElementPixmapFunctionERK7QString(
    DomUI *self,
    const QString *a) {
  self->setElementPixmapFunction(*a);
}

//  bool DomUI::hasElementPixmapFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI24hasElementPixmapFunctionEv(const DomUI *self) {
  return self->hasElementPixmapFunction();
}

//  void DomUI::clearElementPixmapFunction()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI26clearElementPixmapFunctionEv(DomUI *self) {
  self->clearElementPixmapFunction();
}

//  DomCustomWidgets *DomUI::elementCustomWidgets() const
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_ZNK5DomUI20elementCustomWidgetsEv(
    const DomUI *self) {
  return self->elementCustomWidgets();
}

//  DomCustomWidgets *DomUI::takeElementCustomWidgets()
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_ZN5DomUI24takeElementCustomWidgetsEv(DomUI *self) {
  return self->takeElementCustomWidgets();
}

//  void DomUI::setElementCustomWidgets(DomCustomWidgets *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23setElementCustomWidgetsEP16DomCustomWidgets(
    DomUI *self,
    DomCustomWidgets *a) {
  self->setElementCustomWidgets(a);
}

//  bool DomUI::hasElementCustomWidgets() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI23hasElementCustomWidgetsEv(const DomUI *self) {
  return self->hasElementCustomWidgets();
}

//  void DomUI::clearElementCustomWidgets()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI25clearElementCustomWidgetsEv(DomUI *self) {
  self->clearElementCustomWidgets();
}

//  DomTabStops *DomUI::elementTabStops() const
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_ZNK5DomUI15elementTabStopsEv(const DomUI *self) {
  return self->elementTabStops();
}

//  DomTabStops *DomUI::takeElementTabStops()
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_ZN5DomUI19takeElementTabStopsEv(DomUI *self) {
  return self->takeElementTabStops();
}

//  void DomUI::setElementTabStops(DomTabStops *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI18setElementTabStopsEP11DomTabStops(
    DomUI *self,
    DomTabStops *a) {
  self->setElementTabStops(a);
}

//  bool DomUI::hasElementTabStops() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI18hasElementTabStopsEv(const DomUI *self) {
  return self->hasElementTabStops();
}

//  void DomUI::clearElementTabStops()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI20clearElementTabStopsEv(DomUI *self) {
  self->clearElementTabStops();
}

//  DomIncludes *DomUI::elementIncludes() const
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_ZNK5DomUI15elementIncludesEv(const DomUI *self) {
  return self->elementIncludes();
}

//  DomIncludes *DomUI::takeElementIncludes()
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_ZN5DomUI19takeElementIncludesEv(DomUI *self) {
  return self->takeElementIncludes();
}

//  void DomUI::setElementIncludes(DomIncludes *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI18setElementIncludesEP11DomIncludes(
    DomUI *self,
    DomIncludes *a) {
  self->setElementIncludes(a);
}

//  bool DomUI::hasElementIncludes() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI18hasElementIncludesEv(const DomUI *self) {
  return self->hasElementIncludes();
}

//  void DomUI::clearElementIncludes()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI20clearElementIncludesEv(DomUI *self) {
  self->clearElementIncludes();
}

//  DomResources *DomUI::elementResources() const
extern "C" Q_DECL_EXPORT
DomResources *ritual_ZNK5DomUI16elementResourcesEv(const DomUI *self) {
  return self->elementResources();
}

//  DomResources *DomUI::takeElementResources()
extern "C" Q_DECL_EXPORT
DomResources *ritual_ZN5DomUI20takeElementResourcesEv(DomUI *self) {
  return self->takeElementResources();
}

//  void DomUI::setElementResources(DomResources *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI19setElementResourcesEP12DomResources(
    DomUI *self,
    DomResources *a) {
  self->setElementResources(a);
}

//  bool DomUI::hasElementResources() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI19hasElementResourcesEv(const DomUI *self) {
  return self->hasElementResources();
}

//  void DomUI::clearElementResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21clearElementResourcesEv(DomUI *self) {
  self->clearElementResources();
}

//  DomConnections *DomUI::elementConnections() const
extern "C" Q_DECL_EXPORT
DomConnections *ritual_ZNK5DomUI18elementConnectionsEv(const DomUI *self) {
  return self->elementConnections();
}

//  DomConnections *DomUI::takeElementConnections()
extern "C" Q_DECL_EXPORT
DomConnections *ritual_ZN5DomUI22takeElementConnectionsEv(DomUI *self) {
  return self->takeElementConnections();
}

//  void DomUI::setElementConnections(DomConnections *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI21setElementConnectionsEP14DomConnections(
    DomUI *self,
    DomConnections *a) {
  self->setElementConnections(a);
}

//  bool DomUI::hasElementConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI21hasElementConnectionsEv(const DomUI *self) {
  return self->hasElementConnections();
}

//  void DomUI::clearElementConnections()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI23clearElementConnectionsEv(DomUI *self) {
  self->clearElementConnections();
}

//  DomDesignerData *DomUI::elementDesignerdata() const
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_ZNK5DomUI19elementDesignerdataEv(const DomUI *self) {
  return self->elementDesignerdata();
}

//  DomDesignerData *DomUI::takeElementDesignerdata()
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_ZN5DomUI23takeElementDesignerdataEv(DomUI *self) {
  return self->takeElementDesignerdata();
}

//  void DomUI::setElementDesignerdata(DomDesignerData *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI22setElementDesignerdataEP15DomDesignerData(
    DomUI *self,
    DomDesignerData *a) {
  self->setElementDesignerdata(a);
}

//  bool DomUI::hasElementDesignerdata() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI22hasElementDesignerdataEv(const DomUI *self) {
  return self->hasElementDesignerdata();
}

//  void DomUI::clearElementDesignerdata()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI24clearElementDesignerdataEv(DomUI *self) {
  self->clearElementDesignerdata();
}

//  DomSlots *DomUI::elementSlots() const
extern "C" Q_DECL_EXPORT
DomSlots *ritual_ZNK5DomUI12elementSlotsEv(const DomUI *self) {
  return self->elementSlots();
}

//  DomSlots *DomUI::takeElementSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_ZN5DomUI16takeElementSlotsEv(DomUI *self) {
  return self->takeElementSlots();
}

//  void DomUI::setElementSlots(DomSlots *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI15setElementSlotsEP8DomSlots(DomUI *self, DomSlots *a) {
  self->setElementSlots(a);
}

//  bool DomUI::hasElementSlots() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI15hasElementSlotsEv(const DomUI *self) {
  return self->hasElementSlots();
}

//  void DomUI::clearElementSlots()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI17clearElementSlotsEv(DomUI *self) {
  self->clearElementSlots();
}

//  DomButtonGroups *DomUI::elementButtonGroups() const
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_ZNK5DomUI19elementButtonGroupsEv(const DomUI *self) {
  return self->elementButtonGroups();
}

//  DomButtonGroups *DomUI::takeElementButtonGroups()
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_ZN5DomUI23takeElementButtonGroupsEv(DomUI *self) {
  return self->takeElementButtonGroups();
}

//  void DomUI::setElementButtonGroups(DomButtonGroups *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI22setElementButtonGroupsEP15DomButtonGroups(
    DomUI *self,
    DomButtonGroups *a) {
  self->setElementButtonGroups(a);
}

//  bool DomUI::hasElementButtonGroups() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK5DomUI22hasElementButtonGroupsEv(const DomUI *self) {
  return self->hasElementButtonGroups();
}

//  void DomUI::clearElementButtonGroups()
extern "C" Q_DECL_EXPORT
void ritual_ZN5DomUI24clearElementButtonGroupsEv(DomUI *self) {
  self->clearElementButtonGroups();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomUI::m_attr_version
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI14m_attr_version(DomUI *self) {
  return new QString(self->m_attr_version);
}

//  writes the data member QString DomUI::m_attr_version
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI14m_attr_version(DomUI *self, const QString *value) {
  self->m_attr_version = *value;
}

//  reads the data member bool DomUI::m_has_attr_version
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI18m_has_attr_version(DomUI *self) {
  return self->m_has_attr_version;
}

//  writes the data member bool DomUI::m_has_attr_version
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI18m_has_attr_version(DomUI *self, bool value) {
  self->m_has_attr_version = value;
}

//  reads the data member QString DomUI::m_attr_language
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI15m_attr_language(DomUI *self) {
  return new QString(self->m_attr_language);
}

//  writes the data member QString DomUI::m_attr_language
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI15m_attr_language(DomUI *self, const QString *value) {
  self->m_attr_language = *value;
}

//  reads the data member bool DomUI::m_has_attr_language
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI19m_has_attr_language(DomUI *self) {
  return self->m_has_attr_language;
}

//  writes the data member bool DomUI::m_has_attr_language
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI19m_has_attr_language(DomUI *self, bool value) {
  self->m_has_attr_language = value;
}

//  reads the data member QString DomUI::m_attr_displayname
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI18m_attr_displayname(DomUI *self) {
  return new QString(self->m_attr_displayname);
}

//  writes the data member QString DomUI::m_attr_displayname
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI18m_attr_displayname(
    DomUI *self,
    const QString *value) {
  self->m_attr_displayname = *value;
}

//  reads the data member bool DomUI::m_has_attr_displayname
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI22m_has_attr_displayname(DomUI *self) {
  return self->m_has_attr_displayname;
}

//  writes the data member bool DomUI::m_has_attr_displayname
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI22m_has_attr_displayname(DomUI *self, bool value) {
  self->m_has_attr_displayname = value;
}

//  reads the data member bool DomUI::m_attr_idbasedtr
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI16m_attr_idbasedtr(DomUI *self) {
  return self->m_attr_idbasedtr;
}

//  writes the data member bool DomUI::m_attr_idbasedtr
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_attr_idbasedtr(DomUI *self, bool value) {
  self->m_attr_idbasedtr = value;
}

//  reads the data member bool DomUI::m_has_attr_idbasedtr
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI20m_has_attr_idbasedtr(DomUI *self) {
  return self->m_has_attr_idbasedtr;
}

//  writes the data member bool DomUI::m_has_attr_idbasedtr
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI20m_has_attr_idbasedtr(DomUI *self, bool value) {
  self->m_has_attr_idbasedtr = value;
}

//  reads the data member QString DomUI::m_attr_label
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI12m_attr_label(DomUI *self) {
  return new QString(self->m_attr_label);
}

//  writes the data member QString DomUI::m_attr_label
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI12m_attr_label(DomUI *self, const QString *value) {
  self->m_attr_label = *value;
}

//  reads the data member bool DomUI::m_has_attr_label
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI16m_has_attr_label(DomUI *self) {
  return self->m_has_attr_label;
}

//  writes the data member bool DomUI::m_has_attr_label
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_has_attr_label(DomUI *self, bool value) {
  self->m_has_attr_label = value;
}

//  reads the data member bool DomUI::m_attr_connectslotsbyname
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI25m_attr_connectslotsbyname(DomUI *self) {
  return self->m_attr_connectslotsbyname;
}

//  writes the data member bool DomUI::m_attr_connectslotsbyname
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI25m_attr_connectslotsbyname(DomUI *self, bool value) {
  self->m_attr_connectslotsbyname = value;
}

//  reads the data member bool DomUI::m_has_attr_connectslotsbyname
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI29m_has_attr_connectslotsbyname(DomUI *self) {
  return self->m_has_attr_connectslotsbyname;
}

//  writes the data member bool DomUI::m_has_attr_connectslotsbyname
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI29m_has_attr_connectslotsbyname(
    DomUI *self,
    bool value) {
  self->m_has_attr_connectslotsbyname = value;
}

//  reads the data member int DomUI::m_attr_stdsetdef
extern "C" Q_DECL_EXPORT
int ritual_get_5DomUI16m_attr_stdsetdef(DomUI *self) {
  return self->m_attr_stdsetdef;
}

//  writes the data member int DomUI::m_attr_stdsetdef
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_attr_stdsetdef(DomUI *self, int value) {
  self->m_attr_stdsetdef = value;
}

//  reads the data member bool DomUI::m_has_attr_stdsetdef
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI20m_has_attr_stdsetdef(DomUI *self) {
  return self->m_has_attr_stdsetdef;
}

//  writes the data member bool DomUI::m_has_attr_stdsetdef
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI20m_has_attr_stdsetdef(DomUI *self, bool value) {
  self->m_has_attr_stdsetdef = value;
}

//  reads the data member int DomUI::m_attr_stdSetDef
extern "C" Q_DECL_EXPORT
int ritual_get_5DomUI16m_attr_stdSetDef(DomUI *self) {
  return self->m_attr_stdSetDef;
}

//  writes the data member int DomUI::m_attr_stdSetDef
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_attr_stdSetDef(DomUI *self, int value) {
  self->m_attr_stdSetDef = value;
}

//  reads the data member bool DomUI::m_has_attr_stdSetDef
extern "C" Q_DECL_EXPORT
bool ritual_get_5DomUI20m_has_attr_stdSetDef(DomUI *self) {
  return self->m_has_attr_stdSetDef;
}

//  writes the data member bool DomUI::m_has_attr_stdSetDef
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI20m_has_attr_stdSetDef(DomUI *self, bool value) {
  self->m_has_attr_stdSetDef = value;
}

//  reads the data member uint DomUI::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_5DomUI10m_children(DomUI *self) {
  return self->m_children;
}

//  writes the data member uint DomUI::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI10m_children(DomUI *self, uint value) {
  self->m_children = value;
}

//  reads the data member QString DomUI::m_author
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI8m_author(DomUI *self) {
  return new QString(self->m_author);
}

//  writes the data member QString DomUI::m_author
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI8m_author(DomUI *self, const QString *value) {
  self->m_author = *value;
}

//  reads the data member QString DomUI::m_comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI9m_comment(DomUI *self) {
  return new QString(self->m_comment);
}

//  writes the data member QString DomUI::m_comment
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI9m_comment(DomUI *self, const QString *value) {
  self->m_comment = *value;
}

//  reads the data member QString DomUI::m_exportMacro
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI13m_exportMacro(DomUI *self) {
  return new QString(self->m_exportMacro);
}

//  writes the data member QString DomUI::m_exportMacro
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI13m_exportMacro(DomUI *self, const QString *value) {
  self->m_exportMacro = *value;
}

//  reads the data member QString DomUI::m_class
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI7m_class(DomUI *self) {
  return new QString(self->m_class);
}

//  writes the data member QString DomUI::m_class
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI7m_class(DomUI *self, const QString *value) {
  self->m_class = *value;
}

//  reads the data member DomWidget * DomUI::m_widget
extern "C" Q_DECL_EXPORT
DomWidget *ritual_get_5DomUI8m_widget(DomUI *self) {
  return self->m_widget;
}

//  writes the data member DomWidget * DomUI::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI8m_widget(DomUI *self, DomWidget *value) {
  self->m_widget = value;
}

//  reads the data member DomLayoutDefault * DomUI::m_layoutDefault
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_get_5DomUI15m_layoutDefault(DomUI *self) {
  return self->m_layoutDefault;
}

//  writes the data member DomLayoutDefault * DomUI::m_layoutDefault
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI15m_layoutDefault(
    DomUI *self,
    DomLayoutDefault *value) {
  self->m_layoutDefault = value;
}

//  reads the data member DomLayoutFunction * DomUI::m_layoutFunction
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_get_5DomUI16m_layoutFunction(DomUI *self) {
  return self->m_layoutFunction;
}

//  writes the data member DomLayoutFunction * DomUI::m_layoutFunction
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_layoutFunction(
    DomUI *self,
    DomLayoutFunction *value) {
  self->m_layoutFunction = value;
}

//  reads the data member QString DomUI::m_pixmapFunction
extern "C" Q_DECL_EXPORT
QString *ritual_get_5DomUI16m_pixmapFunction(DomUI *self) {
  return new QString(self->m_pixmapFunction);
}

//  writes the data member QString DomUI::m_pixmapFunction
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI16m_pixmapFunction(DomUI *self, const QString *value) {
  self->m_pixmapFunction = *value;
}

//  reads the data member DomCustomWidgets * DomUI::m_customWidgets
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_get_5DomUI15m_customWidgets(DomUI *self) {
  return self->m_customWidgets;
}

//  writes the data member DomCustomWidgets * DomUI::m_customWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI15m_customWidgets(
    DomUI *self,
    DomCustomWidgets *value) {
  self->m_customWidgets = value;
}

//  reads the data member DomTabStops * DomUI::m_tabStops
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_get_5DomUI10m_tabStops(DomUI *self) {
  return self->m_tabStops;
}

//  writes the data member DomTabStops * DomUI::m_tabStops
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI10m_tabStops(DomUI *self, DomTabStops *value) {
  self->m_tabStops = value;
}

//  reads the data member DomIncludes * DomUI::m_includes
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_get_5DomUI10m_includes(DomUI *self) {
  return self->m_includes;
}

//  writes the data member DomIncludes * DomUI::m_includes
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI10m_includes(DomUI *self, DomIncludes *value) {
  self->m_includes = value;
}

//  reads the data member DomResources * DomUI::m_resources
extern "C" Q_DECL_EXPORT
DomResources *ritual_get_5DomUI11m_resources(DomUI *self) {
  return self->m_resources;
}

//  writes the data member DomResources * DomUI::m_resources
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI11m_resources(DomUI *self, DomResources *value) {
  self->m_resources = value;
}

//  reads the data member DomConnections * DomUI::m_connections
extern "C" Q_DECL_EXPORT
DomConnections *ritual_get_5DomUI13m_connections(DomUI *self) {
  return self->m_connections;
}

//  writes the data member DomConnections * DomUI::m_connections
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI13m_connections(DomUI *self, DomConnections *value) {
  self->m_connections = value;
}

//  reads the data member DomDesignerData * DomUI::m_designerdata
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_get_5DomUI14m_designerdata(DomUI *self) {
  return self->m_designerdata;
}

//  writes the data member DomDesignerData * DomUI::m_designerdata
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI14m_designerdata(DomUI *self, DomDesignerData *value) {
  self->m_designerdata = value;
}

//  reads the data member DomSlots * DomUI::m_slots
extern "C" Q_DECL_EXPORT
DomSlots *ritual_get_5DomUI7m_slots(DomUI *self) {
  return self->m_slots;
}

//  writes the data member DomSlots * DomUI::m_slots
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI7m_slots(DomUI *self, DomSlots *value) {
  self->m_slots = value;
}

//  reads the data member DomButtonGroups * DomUI::m_buttonGroups
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_get_5DomUI14m_buttonGroups(DomUI *self) {
  return self->m_buttonGroups;
}

//  writes the data member DomButtonGroups * DomUI::m_buttonGroups
extern "C" Q_DECL_EXPORT
void ritual_set_5DomUI14m_buttonGroups(DomUI *self, DomButtonGroups *value) {
  self->m_buttonGroups = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomUI, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomUI() {
  return new QMetaType(QMetaType::fromType<DomUI>());
}
