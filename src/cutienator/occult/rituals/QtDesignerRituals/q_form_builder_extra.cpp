//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/formbuilderextra_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/formbuilderextra_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpalette.h>
#include <QtGui/qbrush.h>
#include <QtCore/qanystringview.h>
#include <QtCore/qlist.h>

//  QFormBuilderExtra::QFormBuilderExtra()
extern "C" Q_DECL_EXPORT
QFormBuilderExtra *ritual_ZN17QFormBuilderExtraC1Ev() {
  return new QFormBuilderExtra();
}

//  QFormBuilderExtra::~QFormBuilderExtra()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtraD1Ev(QFormBuilderExtra *self) {
  delete self;
}

//  void QFormBuilderExtra::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra5clearEv(QFormBuilderExtra *self) {
  self->clear();
}

//  DomUI *QFormBuilderExtra::readUi(QIODevice *dev)
extern "C" Q_DECL_EXPORT
DomUI *ritual_ZN17QFormBuilderExtra6readUiEP9QIODevice(
    QFormBuilderExtra *self,
    QIODevice *dev) {
  return self->readUi(dev);
}

//  QString QFormBuilderExtra::msgInvalidUiFile()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra16msgInvalidUiFileEv() {
  return new QString(QFormBuilderExtra::msgInvalidUiFile());
}

//  bool QFormBuilderExtra::applyPropertyInternally(QObject *o, const QString
//      &propertyName, const QVariant &value)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra23applyPropertyInternallyEP7QObjectRK7QStringRK8QVariant(
    QFormBuilderExtra *self,
    QObject *o,
    const QString *propertyName,
    const QVariant *value) {
  return self->applyPropertyInternally(o, *propertyName, *value);
}

//  void QFormBuilderExtra::applyInternalProperties() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QFormBuilderExtra23applyInternalPropertiesEv(
    const QFormBuilderExtra *self) {
  self->applyInternalProperties();
}

//  bool QFormBuilderExtra::applyBuddy(const QString &buddyName, BuddyMode
//      applyMode, QLabel *label)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra10applyBuddyERK7QStringNS_9BuddyModeEP6QLabel(
    const QString *buddyName,
    QFormBuilderExtra::BuddyMode applyMode,
    QLabel *label) {
  return QFormBuilderExtra::applyBuddy(*buddyName, applyMode, label);
}

//  const QPointer<QWidget> &QFormBuilderExtra::parentWidget() const
extern "C" Q_DECL_EXPORT
const QPointer<QWidget> *ritual_ZNK17QFormBuilderExtra12parentWidgetEv(
    const QFormBuilderExtra *self) {
  return &(self->parentWidget());
}

//  bool QFormBuilderExtra::parentWidgetIsSet() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QFormBuilderExtra17parentWidgetIsSetEv(
    const QFormBuilderExtra *self) {
  return self->parentWidgetIsSet();
}

//  void QFormBuilderExtra::setParentWidget(const QPointer<QWidget> &w)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra15setParentWidgetERK8QPointerI7QWidgetE(
    QFormBuilderExtra *self,
    const QPointer<QWidget> *w) {
  self->setParentWidget(*w);
}

//  void QFormBuilderExtra::setProcessingLayoutWidget(bool processing)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra25setProcessingLayoutWidgetEb(
    QFormBuilderExtra *self,
    bool processing) {
  self->setProcessingLayoutWidget(processing);
}

//  bool QFormBuilderExtra::processingLayoutWidget() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QFormBuilderExtra22processingLayoutWidgetEv(
    const QFormBuilderExtra *self) {
  return self->processingLayoutWidget();
}

//  void QFormBuilderExtra::setResourceBuilder(QResourceBuilder *builder)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra18setResourceBuilderEP16QResourceBuilder(
    QFormBuilderExtra *self,
    QResourceBuilder *builder) {
  self->setResourceBuilder(builder);
}

//  QResourceBuilder *QFormBuilderExtra::resourceBuilder() const
extern "C" Q_DECL_EXPORT
QResourceBuilder *ritual_ZNK17QFormBuilderExtra15resourceBuilderEv(
    const QFormBuilderExtra *self) {
  return self->resourceBuilder();
}

//  void QFormBuilderExtra::setTextBuilder(QTextBuilder *builder)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra14setTextBuilderEP12QTextBuilder(
    QFormBuilderExtra *self,
    QTextBuilder *builder) {
  self->setTextBuilder(builder);
}

//  QTextBuilder *QFormBuilderExtra::textBuilder() const
extern "C" Q_DECL_EXPORT
QTextBuilder *ritual_ZNK17QFormBuilderExtra11textBuilderEv(
    const QFormBuilderExtra *self) {
  return self->textBuilder();
}

//  void QFormBuilderExtra::storeCustomWidgetData(const QString &className,
//      const DomCustomWidget *d)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra21storeCustomWidgetDataERK7QStringPK15DomCustomWidget(
    QFormBuilderExtra *self,
    const QString *className,
    const DomCustomWidget *d) {
  self->storeCustomWidgetData(*className, d);
}

//  QString QFormBuilderExtra::customWidgetAddPageMethod(const QString
//      &className) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QFormBuilderExtra25customWidgetAddPageMethodERK7QString(
    const QFormBuilderExtra *self,
    const QString *className) {
  return new QString(self->customWidgetAddPageMethod(*className));
}

//  QString QFormBuilderExtra::customWidgetBaseClass(const QString
//      &className) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QFormBuilderExtra21customWidgetBaseClassERK7QString(
    const QFormBuilderExtra *self,
    const QString *className) {
  return new QString(self->customWidgetBaseClass(*className));
}

//  bool QFormBuilderExtra::isCustomWidgetContainer(const QString &className)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QFormBuilderExtra23isCustomWidgetContainerERK7QString(
    const QFormBuilderExtra *self,
    const QString *className) {
  return self->isCustomWidgetContainer(*className);
}

//  void QFormBuilderExtra::registerButtonGroups(const DomButtonGroups
//      *groups)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra20registerButtonGroupsEPK15DomButtonGroups(
    QFormBuilderExtra *self,
    const DomButtonGroups *groups) {
  self->registerButtonGroups(groups);
}

//  const ButtonGroupHash &QFormBuilderExtra::buttonGroups() const
extern "C" Q_DECL_EXPORT
const QFormBuilderExtra::ButtonGroupHash *ritual_ZNK17QFormBuilderExtra12buttonGroupsEv(
    const QFormBuilderExtra *self) {
  return &(self->buttonGroups());
}

//  ButtonGroupHash &QFormBuilderExtra::buttonGroups()
extern "C" Q_DECL_EXPORT
QFormBuilderExtra::ButtonGroupHash *ritual_ZN17QFormBuilderExtra12buttonGroupsEv(
    QFormBuilderExtra *self) {
  return &(self->buttonGroups());
}

//  void QFormBuilderExtra::getLayoutMargins(const QList<DomProperty *>
//      &properties, int *left, int *top, int *right, int *bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra16getLayoutMarginsERK5QListIP11DomPropertyEPiS6_S6_S6_(
    const QList<DomProperty *> *properties,
    int *left,
    int *top,
    int *right,
    int *bottom) {
  QFormBuilderExtra::getLayoutMargins(*properties, left, top, right, bottom);
}

//  QString QFormBuilderExtra::boxLayoutStretch(const QBoxLayout *a0)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra16boxLayoutStretchEPK10QBoxLayout(
    const QBoxLayout *a0) {
  return new QString(QFormBuilderExtra::boxLayoutStretch(a0));
}

//  bool QFormBuilderExtra::setBoxLayoutStretch(const QString &a0, QBoxLayout
//      *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra19setBoxLayoutStretchERK7QStringP10QBoxLayout(
    const QString *a0,
    QBoxLayout *a1) {
  return QFormBuilderExtra::setBoxLayoutStretch(*a0, a1);
}

//  void QFormBuilderExtra::clearBoxLayoutStretch(QBoxLayout *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra21clearBoxLayoutStretchEP10QBoxLayout(
    QBoxLayout *a0) {
  QFormBuilderExtra::clearBoxLayoutStretch(a0);
}

//  QString QFormBuilderExtra::gridLayoutRowStretch(const QGridLayout *a0)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra20gridLayoutRowStretchEPK11QGridLayout(
    const QGridLayout *a0) {
  return new QString(QFormBuilderExtra::gridLayoutRowStretch(a0));
}

//  bool QFormBuilderExtra::setGridLayoutRowStretch(const QString &a0,
//      QGridLayout *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra23setGridLayoutRowStretchERK7QStringP11QGridLayout(
    const QString *a0,
    QGridLayout *a1) {
  return QFormBuilderExtra::setGridLayoutRowStretch(*a0, a1);
}

//  void QFormBuilderExtra::clearGridLayoutRowStretch(QGridLayout *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra25clearGridLayoutRowStretchEP11QGridLayout(
    QGridLayout *a0) {
  QFormBuilderExtra::clearGridLayoutRowStretch(a0);
}

//  QString QFormBuilderExtra::gridLayoutColumnStretch(const QGridLayout *a0)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra23gridLayoutColumnStretchEPK11QGridLayout(
    const QGridLayout *a0) {
  return new QString(QFormBuilderExtra::gridLayoutColumnStretch(a0));
}

//  bool QFormBuilderExtra::setGridLayoutColumnStretch(const QString &a0,
//      QGridLayout *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra26setGridLayoutColumnStretchERK7QStringP11QGridLayout(
    const QString *a0,
    QGridLayout *a1) {
  return QFormBuilderExtra::setGridLayoutColumnStretch(*a0, a1);
}

//  void QFormBuilderExtra::clearGridLayoutColumnStretch(QGridLayout *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra28clearGridLayoutColumnStretchEP11QGridLayout(
    QGridLayout *a0) {
  QFormBuilderExtra::clearGridLayoutColumnStretch(a0);
}

//  QString QFormBuilderExtra::gridLayoutRowMinimumHeight(const QGridLayout
//      *a0)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra26gridLayoutRowMinimumHeightEPK11QGridLayout(
    const QGridLayout *a0) {
  return new QString(QFormBuilderExtra::gridLayoutRowMinimumHeight(a0));
}

//  bool QFormBuilderExtra::setGridLayoutRowMinimumHeight(const QString &a0,
//      QGridLayout *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra29setGridLayoutRowMinimumHeightERK7QStringP11QGridLayout(
    const QString *a0,
    QGridLayout *a1) {
  return QFormBuilderExtra::setGridLayoutRowMinimumHeight(*a0, a1);
}

//  void QFormBuilderExtra::clearGridLayoutRowMinimumHeight(QGridLayout *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra31clearGridLayoutRowMinimumHeightEP11QGridLayout(
    QGridLayout *a0) {
  QFormBuilderExtra::clearGridLayoutRowMinimumHeight(a0);
}

//  QString QFormBuilderExtra::gridLayoutColumnMinimumWidth(const QGridLayout
//      *a0)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QFormBuilderExtra28gridLayoutColumnMinimumWidthEPK11QGridLayout(
    const QGridLayout *a0) {
  return new QString(QFormBuilderExtra::gridLayoutColumnMinimumWidth(a0));
}

//  bool QFormBuilderExtra::setGridLayoutColumnMinimumWidth(const QString
//      &a0, QGridLayout *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra31setGridLayoutColumnMinimumWidthERK7QStringP11QGridLayout(
    const QString *a0,
    QGridLayout *a1) {
  return QFormBuilderExtra::setGridLayoutColumnMinimumWidth(*a0, a1);
}

//  void QFormBuilderExtra::clearGridLayoutColumnMinimumWidth(QGridLayout
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra33clearGridLayoutColumnMinimumWidthEP11QGridLayout(
    QGridLayout *a0) {
  QFormBuilderExtra::clearGridLayoutColumnMinimumWidth(a0);
}

//  void QFormBuilderExtra::setPixmapProperty(DomProperty *p, const
//      std::pair<QString, QString> &ip)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra17setPixmapPropertyEP11DomPropertyRKSt4pairI7QStringS3_E(
    DomProperty *p,
    const std::pair<QString, QString> *ip) {
  QFormBuilderExtra::setPixmapProperty(p, *ip);
}

//  QPalette QFormBuilderExtra::loadPalette(const DomPalette *dom)
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN17QFormBuilderExtra11loadPaletteEPK10DomPalette(
    const DomPalette *dom) {
  return new QPalette(QFormBuilderExtra::loadPalette(dom));
}

//  void QFormBuilderExtra::setupColorGroup(QPalette *palette,
//      QPalette::ColorGroup colorGroup, const DomColorGroup *group)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra15setupColorGroupEP8QPaletteNS0_10ColorGroupEPK13DomColorGroup(
    QPalette *palette,
    QPalette::ColorGroup colorGroup,
    const DomColorGroup *group) {
  QFormBuilderExtra::setupColorGroup(palette, colorGroup, group);
}

//  DomColorGroup *QFormBuilderExtra::saveColorGroup(const QPalette &palette,
//      QPalette::ColorGroup colorGroup)
extern "C" Q_DECL_EXPORT
DomColorGroup *ritual_ZN17QFormBuilderExtra14saveColorGroupERK8QPaletteNS0_10ColorGroupE(
    const QPalette *palette,
    QPalette::ColorGroup colorGroup) {
  return QFormBuilderExtra::saveColorGroup(*palette, colorGroup);
}

//  DomPalette *QFormBuilderExtra::savePalette(const QPalette &palette)
extern "C" Q_DECL_EXPORT
DomPalette *ritual_ZN17QFormBuilderExtra11savePaletteERK8QPalette(
    const QPalette *palette) {
  return QFormBuilderExtra::savePalette(*palette);
}

//  QBrush QFormBuilderExtra::setupBrush(const DomBrush *brush)
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZN17QFormBuilderExtra10setupBrushEPK8DomBrush(
    const DomBrush *brush) {
  return new QBrush(QFormBuilderExtra::setupBrush(brush));
}

//  DomBrush *QFormBuilderExtra::saveBrush(const QBrush &br)
extern "C" Q_DECL_EXPORT
DomBrush *ritual_ZN17QFormBuilderExtra9saveBrushERK6QBrush(
    const QBrush *br) {
  return QFormBuilderExtra::saveBrush(*br);
}

//  DomProperty *QFormBuilderExtra::propertyByName(const QList<DomProperty *>
//      &properties, QAnyStringView needle)
extern "C" Q_DECL_EXPORT
DomProperty *ritual_ZN17QFormBuilderExtra14propertyByNameERK5QListIP11DomPropertyE14QAnyStringView(
    const QList<DomProperty *> *properties,
    const QString *needle) {
  return QFormBuilderExtra::propertyByName(
      *properties,
      QAnyStringView(*needle));
}

//  bool QFormBuilderExtra::isQFontComboBox(const QWidget *w)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QFormBuilderExtra15isQFontComboBoxEPK7QWidget(
    const QWidget *w) {
  return QFormBuilderExtra::isQFontComboBox(w);
}

//  void QFormBuilderExtra::clearResourceBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra20clearResourceBuilderEv(
    QFormBuilderExtra *self) {
  self->clearResourceBuilder();
}

//  void QFormBuilderExtra::clearTextBuilder()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QFormBuilderExtra16clearTextBuilderEv(
    QFormBuilderExtra *self) {
  self->clearTextBuilder();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtUiPlugin/customwidget.h>
#include <QtGui/qaction.h>
#include <QtGui/qactiongroup.h>
#include <QtCore/qversionnumber.h>
#include <QtCore/qdir.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QStringList QFormBuilderExtra::m_pluginPaths
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_17QFormBuilderExtra13m_pluginPaths(
    QFormBuilderExtra *self) {
  return &self->m_pluginPaths;
}

//  writes the data member QStringList QFormBuilderExtra::m_pluginPaths
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra13m_pluginPaths(
    QFormBuilderExtra *self,
    const QList<QString> *value) {
  self->m_pluginPaths = *value;
}

//  reads the data member QMap<QString, QDesignerCustomWidgetInterface *>
//      QFormBuilderExtra::m_customWidgets
extern "C" Q_DECL_EXPORT
QMap<QString, QDesignerCustomWidgetInterface *> *ritual_get_17QFormBuilderExtra15m_customWidgets(
    QFormBuilderExtra *self) {
  return &self->m_customWidgets;
}

//  writes the data member QMap<QString, QDesignerCustomWidgetInterface *>
//      QFormBuilderExtra::m_customWidgets
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra15m_customWidgets(
    QFormBuilderExtra *self,
    const QMap<QString, QDesignerCustomWidgetInterface *> *value) {
  self->m_customWidgets = *value;
}

//  reads the data member QHash<QString, QAction *>
//      QFormBuilderExtra::m_actions
extern "C" Q_DECL_EXPORT
QHash<QString, QAction *> *ritual_get_17QFormBuilderExtra9m_actions(
    QFormBuilderExtra *self) {
  return &self->m_actions;
}

//  writes the data member QHash<QString, QAction *>
//      QFormBuilderExtra::m_actions
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra9m_actions(
    QFormBuilderExtra *self,
    const QHash<QString, QAction *> *value) {
  self->m_actions = *value;
}

//  reads the data member QHash<QString, QActionGroup *>
//      QFormBuilderExtra::m_actionGroups
extern "C" Q_DECL_EXPORT
QHash<QString, QActionGroup *> *ritual_get_17QFormBuilderExtra14m_actionGroups(
    QFormBuilderExtra *self) {
  return &self->m_actionGroups;
}

//  writes the data member QHash<QString, QActionGroup *>
//      QFormBuilderExtra::m_actionGroups
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra14m_actionGroups(
    QFormBuilderExtra *self,
    const QHash<QString, QActionGroup *> *value) {
  self->m_actionGroups = *value;
}

//  reads the data member bool QFormBuilderExtra::m_fullyQualifiedEnums
extern "C" Q_DECL_EXPORT
bool ritual_get_17QFormBuilderExtra21m_fullyQualifiedEnums(
    QFormBuilderExtra *self) {
  return self->m_fullyQualifiedEnums;
}

//  writes the data member bool QFormBuilderExtra::m_fullyQualifiedEnums
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra21m_fullyQualifiedEnums(
    QFormBuilderExtra *self,
    bool value) {
  self->m_fullyQualifiedEnums = value;
}

//  reads the data member QVersionNumber QFormBuilderExtra::m_saveVersion
extern "C" Q_DECL_EXPORT
QVersionNumber *ritual_get_17QFormBuilderExtra13m_saveVersion(
    QFormBuilderExtra *self) {
  return &self->m_saveVersion;
}

//  writes the data member QVersionNumber QFormBuilderExtra::m_saveVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra13m_saveVersion(
    QFormBuilderExtra *self,
    const QVersionNumber *value) {
  self->m_saveVersion = *value;
}

//  reads the data member int QFormBuilderExtra::m_defaultMargin
extern "C" Q_DECL_EXPORT
int ritual_get_17QFormBuilderExtra15m_defaultMargin(
    QFormBuilderExtra *self) {
  return self->m_defaultMargin;
}

//  writes the data member int QFormBuilderExtra::m_defaultMargin
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra15m_defaultMargin(
    QFormBuilderExtra *self,
    int value) {
  self->m_defaultMargin = value;
}

//  reads the data member int QFormBuilderExtra::m_defaultSpacing
extern "C" Q_DECL_EXPORT
int ritual_get_17QFormBuilderExtra16m_defaultSpacing(
    QFormBuilderExtra *self) {
  return self->m_defaultSpacing;
}

//  writes the data member int QFormBuilderExtra::m_defaultSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra16m_defaultSpacing(
    QFormBuilderExtra *self,
    int value) {
  self->m_defaultSpacing = value;
}

//  reads the data member QDir QFormBuilderExtra::m_workingDirectory
extern "C" Q_DECL_EXPORT
QDir *ritual_get_17QFormBuilderExtra18m_workingDirectory(
    QFormBuilderExtra *self) {
  return &self->m_workingDirectory;
}

//  writes the data member QDir QFormBuilderExtra::m_workingDirectory
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra18m_workingDirectory(
    QFormBuilderExtra *self,
    const QDir *value) {
  self->m_workingDirectory = *value;
}

//  reads the data member QString QFormBuilderExtra::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QFormBuilderExtra13m_errorString(
    QFormBuilderExtra *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QFormBuilderExtra::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra13m_errorString(
    QFormBuilderExtra *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  reads the data member QString QFormBuilderExtra::m_language
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QFormBuilderExtra10m_language(
    QFormBuilderExtra *self) {
  return new QString(self->m_language);
}

//  writes the data member QString QFormBuilderExtra::m_language
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra10m_language(
    QFormBuilderExtra *self,
    const QString *value) {
  self->m_language = *value;
}

//  reads the data member bool QFormBuilderExtra::m_layoutWidget
extern "C" Q_DECL_EXPORT
bool ritual_get_17QFormBuilderExtra14m_layoutWidget(
    QFormBuilderExtra *self) {
  return self->m_layoutWidget;
}

//  writes the data member bool QFormBuilderExtra::m_layoutWidget
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra14m_layoutWidget(
    QFormBuilderExtra *self,
    bool value) {
  self->m_layoutWidget = value;
}

//  reads the data member QResourceBuilder *
//      QFormBuilderExtra::m_resourceBuilder
extern "C" Q_DECL_EXPORT
QResourceBuilder *ritual_get_17QFormBuilderExtra17m_resourceBuilder(
    QFormBuilderExtra *self) {
  return self->m_resourceBuilder;
}

//  writes the data member QResourceBuilder *
//      QFormBuilderExtra::m_resourceBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra17m_resourceBuilder(
    QFormBuilderExtra *self,
    QResourceBuilder *value) {
  self->m_resourceBuilder = value;
}

//  reads the data member QTextBuilder * QFormBuilderExtra::m_textBuilder
extern "C" Q_DECL_EXPORT
QTextBuilder *ritual_get_17QFormBuilderExtra13m_textBuilder(
    QFormBuilderExtra *self) {
  return self->m_textBuilder;
}

//  writes the data member QTextBuilder * QFormBuilderExtra::m_textBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra13m_textBuilder(
    QFormBuilderExtra *self,
    QTextBuilder *value) {
  self->m_textBuilder = value;
}

//  reads the data member bool QFormBuilderExtra::m_parentWidgetIsSet
extern "C" Q_DECL_EXPORT
bool ritual_get_17QFormBuilderExtra19m_parentWidgetIsSet(
    QFormBuilderExtra *self) {
  return self->m_parentWidgetIsSet;
}

//  writes the data member bool QFormBuilderExtra::m_parentWidgetIsSet
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra19m_parentWidgetIsSet(
    QFormBuilderExtra *self,
    bool value) {
  self->m_parentWidgetIsSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>

//  reads the data member QHash<QObject *, bool> QFormBuilderExtra::m_laidout
extern "C" Q_DECL_EXPORT
QHash<QObject *, bool> *ritual_get_17QFormBuilderExtra9m_laidout(
    QFormBuilderExtra *self) {
  return &self->m_laidout;
}

//  writes the data member QHash<QObject *, bool>
//      QFormBuilderExtra::m_laidout
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra9m_laidout(
    QFormBuilderExtra *self,
    const QHash<QObject *, bool> *value) {
  self->m_laidout = *value;
}

//  reads the data member QHash<QLabel *, QString>
//      QFormBuilderExtra::m_buddies
extern "C" Q_DECL_EXPORT
QHash<QLabel *, QString> *ritual_get_17QFormBuilderExtra9m_buddies(
    QFormBuilderExtra *self) {
  return &self->m_buddies;
}

//  writes the data member QHash<QLabel *, QString>
//      QFormBuilderExtra::m_buddies
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra9m_buddies(
    QFormBuilderExtra *self,
    const QHash<QLabel *, QString> *value) {
  self->m_buddies = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWidgets/qwidget.h>

//  reads the data member QPointer<QWidget> QFormBuilderExtra::m_parentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_17QFormBuilderExtra14m_parentWidget(
    QFormBuilderExtra *self) {
  return (self->m_parentWidget).data();
}

//  writes the data member QPointer<QWidget>
//      QFormBuilderExtra::m_parentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_17QFormBuilderExtra14m_parentWidget(
    QFormBuilderExtra *self,
    QWidget *value) {
  self->m_parentWidget = QPointer<QWidget>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFormBuilderExtra, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFormBuilderExtra() {
  return new QMetaType(QMetaType::fromType<QFormBuilderExtra>());
}
