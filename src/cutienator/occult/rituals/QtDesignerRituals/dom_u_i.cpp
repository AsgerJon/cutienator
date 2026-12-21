//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomUI, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomUI::DomUI()
extern "C" Q_DECL_EXPORT
DomUI *ritual_cute_dom_u_i_new() {
  return new DomUI();
}

//  DomUI::~DomUI()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_delete(DomUI *self) {
  delete self;
}

//  void DomUI::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_read(DomUI *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomUI::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_write(
    const DomUI *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomUI::hasAttributeVersion() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeVersion(const DomUI *self) {
  return self->hasAttributeVersion();
}

//  QString DomUI::attributeVersion() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_attributeVersion(const DomUI *self) {
  return new QString(self->attributeVersion());
}

//  void DomUI::setAttributeVersion(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeVersion(DomUI *self, const QString *a) {
  self->setAttributeVersion(*a);
}

//  void DomUI::clearAttributeVersion()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeVersion(DomUI *self) {
  self->clearAttributeVersion();
}

//  bool DomUI::hasAttributeLanguage() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeLanguage(const DomUI *self) {
  return self->hasAttributeLanguage();
}

//  QString DomUI::attributeLanguage() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_attributeLanguage(const DomUI *self) {
  return new QString(self->attributeLanguage());
}

//  void DomUI::setAttributeLanguage(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeLanguage(
    DomUI *self,
    const QString *a) {
  self->setAttributeLanguage(*a);
}

//  void DomUI::clearAttributeLanguage()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeLanguage(DomUI *self) {
  self->clearAttributeLanguage();
}

//  bool DomUI::hasAttributeDisplayname() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeDisplayname(const DomUI *self) {
  return self->hasAttributeDisplayname();
}

//  QString DomUI::attributeDisplayname() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_attributeDisplayname(const DomUI *self) {
  return new QString(self->attributeDisplayname());
}

//  void DomUI::setAttributeDisplayname(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeDisplayname(
    DomUI *self,
    const QString *a) {
  self->setAttributeDisplayname(*a);
}

//  void DomUI::clearAttributeDisplayname()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeDisplayname(DomUI *self) {
  self->clearAttributeDisplayname();
}

//  bool DomUI::hasAttributeIdbasedtr() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeIdbasedtr(const DomUI *self) {
  return self->hasAttributeIdbasedtr();
}

//  bool DomUI::attributeIdbasedtr() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_attributeIdbasedtr(const DomUI *self) {
  return self->attributeIdbasedtr();
}

//  void DomUI::setAttributeIdbasedtr(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeIdbasedtr(DomUI *self, bool a) {
  self->setAttributeIdbasedtr(a);
}

//  void DomUI::clearAttributeIdbasedtr()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeIdbasedtr(DomUI *self) {
  self->clearAttributeIdbasedtr();
}

//  bool DomUI::hasAttributeLabel() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeLabel(const DomUI *self) {
  return self->hasAttributeLabel();
}

//  QString DomUI::attributeLabel() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_attributeLabel(const DomUI *self) {
  return new QString(self->attributeLabel());
}

//  void DomUI::setAttributeLabel(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeLabel(DomUI *self, const QString *a) {
  self->setAttributeLabel(*a);
}

//  void DomUI::clearAttributeLabel()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeLabel(DomUI *self) {
  self->clearAttributeLabel();
}

//  bool DomUI::hasAttributeConnectslotsbyname() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeConnectslotsbyname(const DomUI *self) {
  return self->hasAttributeConnectslotsbyname();
}

//  bool DomUI::attributeConnectslotsbyname() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_attributeConnectslotsbyname(const DomUI *self) {
  return self->attributeConnectslotsbyname();
}

//  void DomUI::setAttributeConnectslotsbyname(bool a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeConnectslotsbyname(
    DomUI *self,
    bool a) {
  self->setAttributeConnectslotsbyname(a);
}

//  void DomUI::clearAttributeConnectslotsbyname()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeConnectslotsbyname(DomUI *self) {
  self->clearAttributeConnectslotsbyname();
}

//  bool DomUI::hasAttributeStdsetdef() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeStdsetdef(const DomUI *self) {
  return self->hasAttributeStdsetdef();
}

//  int DomUI::attributeStdsetdef() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_u_i_attributeStdsetdef(const DomUI *self) {
  return self->attributeStdsetdef();
}

//  void DomUI::setAttributeStdsetdef(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeStdsetdef(DomUI *self, int a) {
  self->setAttributeStdsetdef(a);
}

//  void DomUI::clearAttributeStdsetdef()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeStdsetdef(DomUI *self) {
  self->clearAttributeStdsetdef();
}

//  bool DomUI::hasAttributeStdSetDef() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasAttributeStdSetDef(const DomUI *self) {
  return self->hasAttributeStdSetDef();
}

//  int DomUI::attributeStdSetDef() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_u_i_attributeStdSetDef(const DomUI *self) {
  return self->attributeStdSetDef();
}

//  void DomUI::setAttributeStdSetDef(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setAttributeStdSetDef(DomUI *self, int a) {
  self->setAttributeStdSetDef(a);
}

//  void DomUI::clearAttributeStdSetDef()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearAttributeStdSetDef(DomUI *self) {
  self->clearAttributeStdSetDef();
}

//  QString DomUI::elementAuthor() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_elementAuthor(const DomUI *self) {
  return new QString(self->elementAuthor());
}

//  void DomUI::setElementAuthor(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementAuthor(DomUI *self, const QString *a) {
  self->setElementAuthor(*a);
}

//  bool DomUI::hasElementAuthor() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementAuthor(const DomUI *self) {
  return self->hasElementAuthor();
}

//  void DomUI::clearElementAuthor()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementAuthor(DomUI *self) {
  self->clearElementAuthor();
}

//  QString DomUI::elementComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_elementComment(const DomUI *self) {
  return new QString(self->elementComment());
}

//  void DomUI::setElementComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementComment(DomUI *self, const QString *a) {
  self->setElementComment(*a);
}

//  bool DomUI::hasElementComment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementComment(const DomUI *self) {
  return self->hasElementComment();
}

//  void DomUI::clearElementComment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementComment(DomUI *self) {
  self->clearElementComment();
}

//  QString DomUI::elementExportMacro() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_elementExportMacro(const DomUI *self) {
  return new QString(self->elementExportMacro());
}

//  void DomUI::setElementExportMacro(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementExportMacro(
    DomUI *self,
    const QString *a) {
  self->setElementExportMacro(*a);
}

//  bool DomUI::hasElementExportMacro() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementExportMacro(const DomUI *self) {
  return self->hasElementExportMacro();
}

//  void DomUI::clearElementExportMacro()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementExportMacro(DomUI *self) {
  self->clearElementExportMacro();
}

//  QString DomUI::elementClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_elementClass(const DomUI *self) {
  return new QString(self->elementClass());
}

//  void DomUI::setElementClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementClass(DomUI *self, const QString *a) {
  self->setElementClass(*a);
}

//  bool DomUI::hasElementClass() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementClass(const DomUI *self) {
  return self->hasElementClass();
}

//  void DomUI::clearElementClass()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementClass(DomUI *self) {
  self->clearElementClass();
}

//  DomWidget * DomUI::elementWidget() const
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_u_i_elementWidget(const DomUI *self) {
  return self->elementWidget();
}

//  DomWidget * DomUI::takeElementWidget()
extern "C" Q_DECL_EXPORT
DomWidget *ritual_cute_dom_u_i_takeElementWidget(DomUI *self) {
  return self->takeElementWidget();
}

//  void DomUI::setElementWidget(DomWidget *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementWidget(DomUI *self, DomWidget *a) {
  self->setElementWidget(a);
}

//  bool DomUI::hasElementWidget() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementWidget(const DomUI *self) {
  return self->hasElementWidget();
}

//  void DomUI::clearElementWidget()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementWidget(DomUI *self) {
  self->clearElementWidget();
}

//  DomLayoutDefault * DomUI::elementLayoutDefault() const
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_cute_dom_u_i_elementLayoutDefault(
    const DomUI *self) {
  return self->elementLayoutDefault();
}

//  DomLayoutDefault * DomUI::takeElementLayoutDefault()
extern "C" Q_DECL_EXPORT
DomLayoutDefault *ritual_cute_dom_u_i_takeElementLayoutDefault(DomUI *self) {
  return self->takeElementLayoutDefault();
}

//  void DomUI::setElementLayoutDefault(DomLayoutDefault *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementLayoutDefault(
    DomUI *self,
    DomLayoutDefault *a) {
  self->setElementLayoutDefault(a);
}

//  bool DomUI::hasElementLayoutDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementLayoutDefault(const DomUI *self) {
  return self->hasElementLayoutDefault();
}

//  void DomUI::clearElementLayoutDefault()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementLayoutDefault(DomUI *self) {
  self->clearElementLayoutDefault();
}

//  DomLayoutFunction * DomUI::elementLayoutFunction() const
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_cute_dom_u_i_elementLayoutFunction(
    const DomUI *self) {
  return self->elementLayoutFunction();
}

//  DomLayoutFunction * DomUI::takeElementLayoutFunction()
extern "C" Q_DECL_EXPORT
DomLayoutFunction *ritual_cute_dom_u_i_takeElementLayoutFunction(
    DomUI *self) {
  return self->takeElementLayoutFunction();
}

//  void DomUI::setElementLayoutFunction(DomLayoutFunction *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementLayoutFunction(
    DomUI *self,
    DomLayoutFunction *a) {
  self->setElementLayoutFunction(a);
}

//  bool DomUI::hasElementLayoutFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementLayoutFunction(const DomUI *self) {
  return self->hasElementLayoutFunction();
}

//  void DomUI::clearElementLayoutFunction()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementLayoutFunction(DomUI *self) {
  self->clearElementLayoutFunction();
}

//  QString DomUI::elementPixmapFunction() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_u_i_elementPixmapFunction(const DomUI *self) {
  return new QString(self->elementPixmapFunction());
}

//  void DomUI::setElementPixmapFunction(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementPixmapFunction(
    DomUI *self,
    const QString *a) {
  self->setElementPixmapFunction(*a);
}

//  bool DomUI::hasElementPixmapFunction() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementPixmapFunction(const DomUI *self) {
  return self->hasElementPixmapFunction();
}

//  void DomUI::clearElementPixmapFunction()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementPixmapFunction(DomUI *self) {
  self->clearElementPixmapFunction();
}

//  DomCustomWidgets * DomUI::elementCustomWidgets() const
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_cute_dom_u_i_elementCustomWidgets(
    const DomUI *self) {
  return self->elementCustomWidgets();
}

//  DomCustomWidgets * DomUI::takeElementCustomWidgets()
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_cute_dom_u_i_takeElementCustomWidgets(DomUI *self) {
  return self->takeElementCustomWidgets();
}

//  void DomUI::setElementCustomWidgets(DomCustomWidgets *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementCustomWidgets(
    DomUI *self,
    DomCustomWidgets *a) {
  self->setElementCustomWidgets(a);
}

//  bool DomUI::hasElementCustomWidgets() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementCustomWidgets(const DomUI *self) {
  return self->hasElementCustomWidgets();
}

//  void DomUI::clearElementCustomWidgets()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementCustomWidgets(DomUI *self) {
  self->clearElementCustomWidgets();
}

//  DomTabStops * DomUI::elementTabStops() const
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_cute_dom_u_i_elementTabStops(const DomUI *self) {
  return self->elementTabStops();
}

//  DomTabStops * DomUI::takeElementTabStops()
extern "C" Q_DECL_EXPORT
DomTabStops *ritual_cute_dom_u_i_takeElementTabStops(DomUI *self) {
  return self->takeElementTabStops();
}

//  void DomUI::setElementTabStops(DomTabStops *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementTabStops(DomUI *self, DomTabStops *a) {
  self->setElementTabStops(a);
}

//  bool DomUI::hasElementTabStops() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementTabStops(const DomUI *self) {
  return self->hasElementTabStops();
}

//  void DomUI::clearElementTabStops()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementTabStops(DomUI *self) {
  self->clearElementTabStops();
}

//  DomIncludes * DomUI::elementIncludes() const
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_cute_dom_u_i_elementIncludes(const DomUI *self) {
  return self->elementIncludes();
}

//  DomIncludes * DomUI::takeElementIncludes()
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_cute_dom_u_i_takeElementIncludes(DomUI *self) {
  return self->takeElementIncludes();
}

//  void DomUI::setElementIncludes(DomIncludes *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementIncludes(DomUI *self, DomIncludes *a) {
  self->setElementIncludes(a);
}

//  bool DomUI::hasElementIncludes() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementIncludes(const DomUI *self) {
  return self->hasElementIncludes();
}

//  void DomUI::clearElementIncludes()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementIncludes(DomUI *self) {
  self->clearElementIncludes();
}

//  DomResources * DomUI::elementResources() const
extern "C" Q_DECL_EXPORT
DomResources *ritual_cute_dom_u_i_elementResources(const DomUI *self) {
  return self->elementResources();
}

//  DomResources * DomUI::takeElementResources()
extern "C" Q_DECL_EXPORT
DomResources *ritual_cute_dom_u_i_takeElementResources(DomUI *self) {
  return self->takeElementResources();
}

//  void DomUI::setElementResources(DomResources *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementResources(DomUI *self, DomResources *a) {
  self->setElementResources(a);
}

//  bool DomUI::hasElementResources() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementResources(const DomUI *self) {
  return self->hasElementResources();
}

//  void DomUI::clearElementResources()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementResources(DomUI *self) {
  self->clearElementResources();
}

//  DomConnections * DomUI::elementConnections() const
extern "C" Q_DECL_EXPORT
DomConnections *ritual_cute_dom_u_i_elementConnections(const DomUI *self) {
  return self->elementConnections();
}

//  DomConnections * DomUI::takeElementConnections()
extern "C" Q_DECL_EXPORT
DomConnections *ritual_cute_dom_u_i_takeElementConnections(DomUI *self) {
  return self->takeElementConnections();
}

//  void DomUI::setElementConnections(DomConnections *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementConnections(
    DomUI *self,
    DomConnections *a) {
  self->setElementConnections(a);
}

//  bool DomUI::hasElementConnections() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementConnections(const DomUI *self) {
  return self->hasElementConnections();
}

//  void DomUI::clearElementConnections()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementConnections(DomUI *self) {
  self->clearElementConnections();
}

//  DomDesignerData * DomUI::elementDesignerdata() const
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_cute_dom_u_i_elementDesignerdata(const DomUI *self) {
  return self->elementDesignerdata();
}

//  DomDesignerData * DomUI::takeElementDesignerdata()
extern "C" Q_DECL_EXPORT
DomDesignerData *ritual_cute_dom_u_i_takeElementDesignerdata(DomUI *self) {
  return self->takeElementDesignerdata();
}

//  void DomUI::setElementDesignerdata(DomDesignerData *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementDesignerdata(
    DomUI *self,
    DomDesignerData *a) {
  self->setElementDesignerdata(a);
}

//  bool DomUI::hasElementDesignerdata() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementDesignerdata(const DomUI *self) {
  return self->hasElementDesignerdata();
}

//  void DomUI::clearElementDesignerdata()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementDesignerdata(DomUI *self) {
  self->clearElementDesignerdata();
}

//  DomSlots * DomUI::elementSlots() const
extern "C" Q_DECL_EXPORT
DomSlots *ritual_cute_dom_u_i_elementSlots(const DomUI *self) {
  return self->elementSlots();
}

//  DomSlots * DomUI::takeElementSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_cute_dom_u_i_takeElementSlots(DomUI *self) {
  return self->takeElementSlots();
}

//  void DomUI::setElementSlots(DomSlots *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementSlots(DomUI *self, DomSlots *a) {
  self->setElementSlots(a);
}

//  bool DomUI::hasElementSlots() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementSlots(const DomUI *self) {
  return self->hasElementSlots();
}

//  void DomUI::clearElementSlots()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementSlots(DomUI *self) {
  self->clearElementSlots();
}

//  DomButtonGroups * DomUI::elementButtonGroups() const
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_cute_dom_u_i_elementButtonGroups(const DomUI *self) {
  return self->elementButtonGroups();
}

//  DomButtonGroups * DomUI::takeElementButtonGroups()
extern "C" Q_DECL_EXPORT
DomButtonGroups *ritual_cute_dom_u_i_takeElementButtonGroups(DomUI *self) {
  return self->takeElementButtonGroups();
}

//  void DomUI::setElementButtonGroups(DomButtonGroups *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_setElementButtonGroups(
    DomUI *self,
    DomButtonGroups *a) {
  self->setElementButtonGroups(a);
}

//  bool DomUI::hasElementButtonGroups() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_u_i_hasElementButtonGroups(const DomUI *self) {
  return self->hasElementButtonGroups();
}

//  void DomUI::clearElementButtonGroups()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_u_i_clearElementButtonGroups(DomUI *self) {
  self->clearElementButtonGroups();
}
