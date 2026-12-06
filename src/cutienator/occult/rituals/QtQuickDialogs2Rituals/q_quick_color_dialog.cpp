//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qquickcolordialog_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qtquickdialogs2global_p.h>
#include <QtQuickDialogs2/QtQuickDialogs2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qquickcolordialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>

//  Only a class built on QQuickColorDialog may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickColorDialog : QQuickColorDialog {
  using QQuickColorDialog::useNativeDialog;
  using QQuickColorDialog::onCreate;
  using QQuickColorDialog::onShow;
};

//  const QMetaObject *QQuickColorDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickColorDialog10metaObjectEv(
    const QQuickColorDialog *self) {
  return self->metaObject();
}

//  void *QQuickColorDialog::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickColorDialog11qt_metacastEPKc(
    QQuickColorDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickColorDialog::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickColorDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickColorDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickColorDialog::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickColorDialog2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickColorDialog::tr(s, c, n));
}

//  const QMetaObject *QQuickColorDialog::qmlExtendedNamespace()
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZN17QQuickColorDialog20qmlExtendedNamespaceEv() {
  return QQuickColorDialog::qmlExtendedNamespace();
}

//  void QQuickColorDialog::qt_qmlMarker_extendedNamespace()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog30qt_qmlMarker_extendedNamespaceEv(
    QQuickColorDialog *self) {
  self->qt_qmlMarker_extendedNamespace();
}

//  QQuickColorDialog::QQuickColorDialog(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickColorDialog *ritual_ZN17QQuickColorDialogC1EP7QObject(
    QObject *parent) {
  return new QQuickColorDialog(parent);
}

//  QColor QQuickColorDialog::selectedColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK17QQuickColorDialog13selectedColorEv(
    const QQuickColorDialog *self) {
  return new QColor(self->selectedColor());
}

//  void QQuickColorDialog::setSelectedColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog16setSelectedColorERK6QColor(
    QQuickColorDialog *self,
    const QColor *color) {
  self->setSelectedColor(*color);
}

//  QColorDialogOptions::ColorDialogOptions QQuickColorDialog::options()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickColorDialog7optionsEv(const QQuickColorDialog *self) {
  return static_cast<int>(self->options().toInt());
}

//  void
//      QQuickColorDialog::setOptions(QColorDialogOptions::ColorDialogOptions
//      options)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog10setOptionsE6QFlagsIN19QColorDialogOptions17ColorDialogOptionEE(
    QQuickColorDialog *self,
    int options) {
  self->setOptions(
      QFlags<QColorDialogOptions::ColorDialogOption>::fromInt(options));
}

//  void QQuickColorDialog::resetOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog12resetOptionsEv(QQuickColorDialog *self) {
  self->resetOptions();
}

//  void QQuickColorDialog::selectedColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog20selectedColorChangedEv(
    QQuickColorDialog *self) {
  self->selectedColorChanged();
}

//  void QQuickColorDialog::optionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog14optionsChangedEv(
    QQuickColorDialog *self) {
  self->optionsChanged();
}

//  bool QQuickColorDialog::useNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK17QQuickColorDialog15useNativeDialogEv(
    const QQuickColorDialog *self) {
  return self->useNativeDialog();
}

//  void QQuickColorDialog::onCreate(QPlatformDialogHelper *dialog)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog8onCreateEP21QPlatformDialogHelper(
    QQuickColorDialog *self,
    QPlatformDialogHelper *dialog) {
  self->onCreate(dialog);
}

//  void QQuickColorDialog::onShow(QPlatformDialogHelper *dialog)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickColorDialog6onShowEP21QPlatformDialogHelper(
    QQuickColorDialog *self,
    QPlatformDialogHelper *dialog) {
  self->onShow(dialog);
}

//  bool QQuickColorDialog::useNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK17QQuickColorDialog15useNativeDialogEv(
    const QQuickColorDialog *self) {
  return static_cast<const OwnQQuickColorDialog *>(self)->OwnQQuickColorDialog::useNativeDialog();
}

//  void QQuickColorDialog::onCreate(QPlatformDialogHelper *dialog)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickColorDialog8onCreateEP21QPlatformDialogHelper(
    QQuickColorDialog *self,
    QPlatformDialogHelper *dialog) {
  static_cast<OwnQQuickColorDialog *>(self)->OwnQQuickColorDialog::onCreate(
      dialog);
}

//  void QQuickColorDialog::onShow(QPlatformDialogHelper *dialog)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickColorDialog6onShowEP21QPlatformDialogHelper(
    QQuickColorDialog *self,
    QPlatformDialogHelper *dialog) {
  static_cast<OwnQQuickColorDialog *>(self)->OwnQQuickColorDialog::onShow(
      dialog);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QColor QQuickColorDialog::m_selectedColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_17QQuickColorDialog15m_selectedColor(
    QQuickColorDialog *self) {
  return &self->m_selectedColor;
}

//  writes the data member QColor QQuickColorDialog::m_selectedColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickColorDialog15m_selectedColor(
    QQuickColorDialog *self,
    const QColor *value) {
  self->m_selectedColor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/6.12.0/QtGui/qpa/qplatformdialoghelper.h>

//  reads the data member QSharedPointer<QColorDialogOptions>
//      QQuickColorDialog::m_options
extern "C" Q_DECL_EXPORT
QSharedPointer<QColorDialogOptions> *ritual_get_17QQuickColorDialog9m_options(
    QQuickColorDialog *self) {
  return new QSharedPointer<QColorDialogOptions>(self->m_options);
}

//  writes the data member QSharedPointer<QColorDialogOptions>
//      QQuickColorDialog::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickColorDialog9m_options(
    QQuickColorDialog *self,
    const QSharedPointer<QColorDialogOptions> *value) {
  self->m_options = value ? *value : QSharedPointer<QColorDialogOptions>();
}

//  a QSharedPointer<QColorDialogOptions> Python holds (get)
extern "C" Q_DECL_EXPORT
QColorDialogOptions *ritual_get_QQuickColorDialog__qsp_QColorDialogOptions(
    QSharedPointer<QColorDialogOptions> *self) {
  return self->get();
}

//  a QSharedPointer<QColorDialogOptions> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QColorDialogOptions> *ritual_share_QQuickColorDialog__qsp_QColorDialogOptions(
    QColorDialogOptions *self) {
  return new QSharedPointer<QColorDialogOptions>(self);
}

//  a QSharedPointer<QColorDialogOptions> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickColorDialog__qsp_QColorDialogOptions(
    QSharedPointer<QColorDialogOptions> *self) {
  delete self;
}
