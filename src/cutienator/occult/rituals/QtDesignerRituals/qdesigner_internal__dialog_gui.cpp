//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/dialoggui_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/dialoggui_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A qdesigner_internal::DialogGui that Python can take functions over in. Every qdesigner_internal::DialogGui
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*Cuteqdesigner_internal_DialogGuiCall0)(const void *, QWidget *, int, int, const QString *, const QString *, int, int, int *);
typedef int (*Cuteqdesigner_internal_DialogGuiCall1)(const void *, QWidget *, int, int, const QString *, const QString *, const QString *, int, int, int *);
typedef int (*Cuteqdesigner_internal_DialogGuiCall2)(const void *, QWidget *, int, int, const QString *, const QString *, const QString *, const QString *, int, int, int *);
typedef QString * (*Cuteqdesigner_internal_DialogGuiCall3)(const void *, QWidget *, const QString *, const QString *, int, int *);
typedef QString * (*Cuteqdesigner_internal_DialogGuiCall4)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef const QList<QString> * (*Cuteqdesigner_internal_DialogGuiCall5)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef QString * (*Cuteqdesigner_internal_DialogGuiCall6)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef QString * (*Cuteqdesigner_internal_DialogGuiCall7)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
typedef const QList<QString> * (*Cuteqdesigner_internal_DialogGuiCall8)(const void *, QWidget *, const QString *, const QString *, const QString *, QString *, int, int *);
class Cuteqdesigner_internal_DialogGui : public qdesigner_internal::DialogGui {
public:
  using qdesigner_internal::DialogGui::DialogGui;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface7messageEP7QWidgetNS_7MessageEN11QMessageBox4IconERK7QStringS7_S7_S7_6QFlagsINS3_14StandardButtonEES9_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface20getExistingDirectoryEP7QWidgetRK7QStringS4_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface15getOpenFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface16getOpenFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface15getSaveFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface20getOpenImageFileNameEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDesignerDialogGuiInterface21getOpenImageFileNamesEP7QWidgetRK7QStringS4_S4_PS2_6QFlagsIN11QFileDialog6OptionEE")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  QMessageBox::StandardButton
  //      qdesigner_internal::DialogGui::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, QMessageBox::StandardButtons buttons,
  //      QMessageBox::StandardButton defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall0>(taken[0]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return qdesigner_internal::DialogGui::message(parent, context, icon, title, text, buttons, defaultButton);
  }

  //  QMessageBox::StandardButton
  //      qdesigner_internal::DialogGui::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, const QString &informativeText,
  //      QMessageBox::StandardButtons buttons, QMessageBox::StandardButton
  //      defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      const QString &informativeText,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall1>(taken[1]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, &informativeText, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return qdesigner_internal::DialogGui::message(parent, context, icon, title, text, informativeText, buttons, defaultButton);
  }

  //  QMessageBox::StandardButton
  //      qdesigner_internal::DialogGui::message(QWidget *parent, Message
  //      context, QMessageBox::Icon icon, const QString &title, const
  //      QString &text, const QString &informativeText, const QString
  //      &detailedText, QMessageBox::StandardButtons buttons,
  //      QMessageBox::StandardButton defaultButton)
  QMessageBox::StandardButton message(
      QWidget *parent,
      QDesignerDialogGuiInterface::Message context,
      QMessageBox::Icon icon,
      const QString &title,
      const QString &text,
      const QString &informativeText,
      const QString &detailedText,
      QMessageBox::StandardButtons buttons,
      QMessageBox::StandardButton defaultButton) override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall2>(taken[2]);
      int cuteGiven = cuteCall(this, parent, static_cast<int>(context), static_cast<int>(icon), &title, &text, &informativeText, &detailedText, static_cast<int>(buttons.toInt()), static_cast<int>(defaultButton), &cuteHandled);
      if (cuteHandled) return static_cast<QMessageBox::StandardButton>(cuteGiven);
    }
    return qdesigner_internal::DialogGui::message(parent, context, icon, title, text, informativeText, detailedText, buttons, defaultButton);
  }

  //  QString qdesigner_internal::DialogGui::getExistingDirectory(QWidget
  //      *parent, const QString &caption, const QString &dir,
  //      QFileDialog::Options options)
  QString getExistingDirectory(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      QFileDialog::Options options) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return qdesigner_internal::DialogGui::getExistingDirectory(parent, caption, dir, options);
  }

  //  QString qdesigner_internal::DialogGui::getOpenFileName(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QString getOpenFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall4>(taken[4]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return qdesigner_internal::DialogGui::getOpenFileName(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QStringList qdesigner_internal::DialogGui::getOpenFileNames(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QStringList getOpenFileNames(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall5>(taken[5]);
      const QList<QString> * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::DialogGui::getOpenFileNames(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QString qdesigner_internal::DialogGui::getSaveFileName(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QString getSaveFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall6>(taken[6]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return qdesigner_internal::DialogGui::getSaveFileName(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QString qdesigner_internal::DialogGui::getOpenImageFileName(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QString getOpenImageFileName(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return qdesigner_internal::DialogGui::getOpenImageFileName(parent, caption, dir, filter, selectedFilter, options);
  }

  //  QStringList
  //      qdesigner_internal::DialogGui::getOpenImageFileNames(QWidget
  //      *parent, const QString &caption, const QString &dir, const
  //      QString &filter, QString *selectedFilter, QFileDialog::Options
  //      options)
  QStringList getOpenImageFileNames(
      QWidget *parent,
      const QString &caption,
      const QString &dir,
      const QString &filter,
      QString *selectedFilter,
      QFileDialog::Options options) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_DialogGuiCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_DialogGuiCall8>(taken[8]);
      const QList<QString> * cuteGiven = cuteCall(this, parent, &caption, &dir, &filter, selectedFilter, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return qdesigner_internal::DialogGui::getOpenImageFileNames(parent, caption, dir, filter, selectedFilter, options);
  }
};

//  qdesigner_internal::DialogGui::DialogGui()
extern "C" Q_DECL_EXPORT
qdesigner_internal::DialogGui *ritual_ZN18qdesigner_internal9DialogGuiC1Ev() {
  return new Cuteqdesigner_internal_DialogGui();
}

//  qdesigner_internal::DialogGui::~DialogGui()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal9DialogGuiD1Ev(
    qdesigner_internal::DialogGui *self) {
  delete self;
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, QMessageBox::StandardButtons buttons,
//      QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, const QString &informativeText, QMessageBox::StandardButtons
//      buttons, QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_S9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, const QString &informativeText, const QString &detailedText,
//      QMessageBox::StandardButtons buttons, QMessageBox::StandardButton
//      defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_S9_S9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    const QString *detailedText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      *detailedText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QString qdesigner_internal::DialogGui::getExistingDirectory(QWidget
//      *parent, const QString &caption, const QString &dir,
//      QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal9DialogGui20getExistingDirectoryEP7QWidgetRK7QStringS5_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    int options) {
  return new QString(
      self->getExistingDirectory(
          parent,
          *caption,
          *dir,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getOpenFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal9DialogGui15getOpenFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getOpenFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QStringList qdesigner_internal::DialogGui::getOpenFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18qdesigner_internal9DialogGui16getOpenFileNamesEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->getOpenFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getSaveFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal9DialogGui15getSaveFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getSaveFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getOpenImageFileName(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal9DialogGui20getOpenImageFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->getOpenImageFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QStringList qdesigner_internal::DialogGui::getOpenImageFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18qdesigner_internal9DialogGui21getOpenImageFileNamesEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->getOpenImageFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QFileIconProvider *qdesigner_internal::DialogGui::ensureIconProvider()
extern "C" Q_DECL_EXPORT
QFileIconProvider *ritual_ZN18qdesigner_internal9DialogGui18ensureIconProviderEv(
    qdesigner_internal::DialogGui *self) {
  return self->ensureIconProvider();
}

//  void qdesigner_internal::DialogGui::initializeImageFileDialog(QFileDialog
//      &fd, QFileDialog::Options options, QFileDialog::FileMode a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal9DialogGui25initializeImageFileDialogER11QFileDialog6QFlagsINS1_6OptionEENS1_8FileModeE(
    qdesigner_internal::DialogGui *self,
    QFileDialog *fd,
    int options,
    QFileDialog::FileMode a2) {
  self->initializeImageFileDialog(
      *fd,
      QFlags<QFileDialog::Option>::fromInt(options),
      a2);
}

//  a Python function taken by a Cuteqdesigner_internal_DialogGui, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_DialogGui(
    qdesigner_internal::DialogGui *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_DialogGui *>(self)->take(key, call);
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, QMessageBox::StandardButtons buttons,
//      QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_own_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->qdesigner_internal::DialogGui::message(
      parent,
      context,
      icon,
      *title,
      *text,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, const QString &informativeText, QMessageBox::StandardButtons
//      buttons, QMessageBox::StandardButton defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_own_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_S9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->qdesigner_internal::DialogGui::message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QMessageBox::StandardButton
//      qdesigner_internal::DialogGui::message(QWidget *parent, Message
//      context, QMessageBox::Icon icon, const QString &title, const QString
//      &text, const QString &informativeText, const QString &detailedText,
//      QMessageBox::StandardButtons buttons, QMessageBox::StandardButton
//      defaultButton)
extern "C" Q_DECL_EXPORT
QMessageBox::StandardButton ritual_own_ZN18qdesigner_internal9DialogGui7messageEP7QWidgetN27QDesignerDialogGuiInterface7MessageEN11QMessageBox4IconERK7QStringS9_S9_S9_6QFlagsINS5_14StandardButtonEESB_(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    QDesignerDialogGuiInterface::Message context,
    QMessageBox::Icon icon,
    const QString *title,
    const QString *text,
    const QString *informativeText,
    const QString *detailedText,
    int buttons,
    QMessageBox::StandardButton defaultButton) {
  return self->qdesigner_internal::DialogGui::message(
      parent,
      context,
      icon,
      *title,
      *text,
      *informativeText,
      *detailedText,
      QFlags<QMessageBox::StandardButton>::fromInt(buttons),
      defaultButton);
}

//  QString qdesigner_internal::DialogGui::getExistingDirectory(QWidget
//      *parent, const QString &caption, const QString &dir,
//      QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN18qdesigner_internal9DialogGui20getExistingDirectoryEP7QWidgetRK7QStringS5_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    int options) {
  return new QString(
      self->qdesigner_internal::DialogGui::getExistingDirectory(
          parent,
          *caption,
          *dir,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getOpenFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN18qdesigner_internal9DialogGui15getOpenFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->qdesigner_internal::DialogGui::getOpenFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getSaveFileName(QWidget *parent,
//      const QString &caption, const QString &dir, const QString &filter,
//      QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN18qdesigner_internal9DialogGui15getSaveFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->qdesigner_internal::DialogGui::getSaveFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QString qdesigner_internal::DialogGui::getOpenImageFileName(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN18qdesigner_internal9DialogGui20getOpenImageFileNameEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QString(
      self->qdesigner_internal::DialogGui::getOpenImageFileName(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QFileIconProvider *
//      qdesigner_internal::DialogGui::m_iconProvider
extern "C" Q_DECL_EXPORT
QFileIconProvider *ritual_get_18qdesigner_internal9DialogGui14m_iconProvider(
    qdesigner_internal::DialogGui *self) {
  return self->m_iconProvider;
}

//  writes the data member QFileIconProvider *
//      qdesigner_internal::DialogGui::m_iconProvider
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal9DialogGui14m_iconProvider(
    qdesigner_internal::DialogGui *self,
    QFileIconProvider *value) {
  self->m_iconProvider = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QStringList qdesigner_internal::DialogGui::getOpenFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZN18qdesigner_internal9DialogGui16getOpenFileNamesEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->qdesigner_internal::DialogGui::getOpenFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  QStringList qdesigner_internal::DialogGui::getOpenImageFileNames(QWidget
//      *parent, const QString &caption, const QString &dir, const QString
//      &filter, QString *selectedFilter, QFileDialog::Options options)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZN18qdesigner_internal9DialogGui21getOpenImageFileNamesEP7QWidgetRK7QStringS5_S5_PS3_6QFlagsIN11QFileDialog6OptionEE(
    qdesigner_internal::DialogGui *self,
    QWidget *parent,
    const QString *caption,
    const QString *dir,
    const QString *filter,
    QString *selectedFilter,
    int options) {
  return new QList<QString>(
      self->qdesigner_internal::DialogGui::getOpenImageFileNames(
          parent,
          *caption,
          *dir,
          *filter,
          selectedFilter,
          QFlags<QFileDialog::Option>::fromInt(options)));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::DialogGui, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_DialogGui() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::DialogGui>());
}
