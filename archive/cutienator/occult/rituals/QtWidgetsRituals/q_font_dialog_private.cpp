//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfontdialog_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(fontdialog)
#if QT_CONFIG(fontdialog)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qfontdialog.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qfontdialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qfont.h>
#include <QtCore/qstring.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformbackingstore.h>
#include <QtWidgets/private/qwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qwindowdefs.h>
#include <QtWidgets/qfontdialog.h>
#include <QtWidgets/private/qfontdialog_p.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qcheckbox.h>
#include <QtWidgets/qcombobox.h>
#include <QtGui/qevent.h>
#include <QtWidgets/qgroupbox.h>
#include <QtWidgets/qlabel.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/qpushbutton.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qdialogbuttonbox.h>
#include <QtWidgets/qheaderview.h>
#include <QtWidgets/qlistview.h>
#include <QtCore/qstringlistmodel.h>
#include <QtGui/qvalidator.h>
#include <QtGui/private/qfontdatabase_p.h>
#include <QtWidgets/private/qdialog_p.h>
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/dialogs/qfontdialog.cpp, line 33, as local:qfontdialog.cpp:QFontListView
class QFontListView : public QListView
{
    Q_OBJECT
public:
    QFontListView(QWidget *parent);
    inline QStringListModel *model() const {
        return static_cast<QStringListModel *>(QListView::model());
    }
    inline void setCurrentItem(int item) {
        QListView::setCurrentIndex(static_cast<QAbstractListModel*>(model())->index(item));
    }
    inline int currentItem() const {
        return QListView::currentIndex().row();
    }
    inline int count() const {
        return model()->rowCount();
    }
    inline QString currentText() const {
        int row = QListView::currentIndex().row();
        return row < 0 ? QString() : model()->stringList().at(row);
    }
    void currentChanged(const QModelIndex &current, const QModelIndex &previous) override {
        QListView::currentChanged(current, previous);
        if (current.isValid())
            emit highlighted(current.row());
    }
    QString text(int i) const {
        return model()->stringList().at(i);
    }
signals:
    void highlighted(int);
};

//  from src/widgets/dialogs/qfontdialog.cpp, line 66, as local:qfontdialog.cpp:QFontListView::QFontListView
inline QFontListView::QFontListView(QWidget *parent)
    : QListView(parent)
{
    setModel(new QStringListModel(parent));
    setEditTriggers(NoEditTriggers);
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 456, as _ZN18QFontDialogPrivate10initHelperEP21QPlatformDialogHelper
inline void QFontDialogPrivate::initHelper(QPlatformDialogHelper *h)
{
    Q_Q(QFontDialog);
    auto *fontDialogHelper = static_cast<QPlatformFontDialogHelper *>(h);
    fontDialogHelper->setOptions(options);
    fontDialogHelper->setCurrentFont(q->currentFont());
    QObject::connect(fontDialogHelper, &QPlatformFontDialogHelper::currentFontChanged,
                     q, &QFontDialog::currentFontChanged);
    QObject::connect(fontDialogHelper, &QPlatformFontDialogHelper::fontSelected,
                     q, &QFontDialog::fontSelected);
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 995, as _ZN18QFontDialogPrivate10setVisibleEb
inline void QFontDialogPrivate::setVisible(bool visible)
{
    // Don't use Q_Q here! This function is called from ~QDialog,
    // so Q_Q calling q_func() invokes undefined behavior (invalid cast in q_func()).
    const auto q = static_cast<QDialog *>(q_ptr);

    if (canBeNativeDialog())
        setNativeDialogVisible(visible);
    if (nativeDialogInUse) {
        // Set WA_DontShowOnScreen so that QDialog::setVisible(visible) below
        // updates the state correctly, but skips showing the non-native version:
        q->setAttribute(Qt::WA_DontShowOnScreen, true);
    } else {
        q->setAttribute(Qt::WA_DontShowOnScreen, false);
    }
    QDialogPrivate::setVisible(visible);
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 468, as _ZN18QFontDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper
inline void QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *)
{
    options->setWindowTitle(q_func()->windowTitle());
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 1041, as _ZNK18QFontDialogPrivate17canBeNativeDialogEv
inline bool QFontDialogPrivate::canBeNativeDialog() const
{
    // Don't use Q_Q here! This function is called from ~QDialog,
    // so Q_Q calling q_func() invokes undefined behavior (invalid cast in q_func()).
    const QDialog * const q = static_cast<const QDialog*>(q_ptr);
    if (nativeDialogInUse)
        return true;
    if (QCoreApplication::testAttribute(Qt::AA_DontUseNativeDialogs)
        || q->testAttribute(Qt::WA_DontShowOnScreen)
        || (options->options() & QFontDialog::DontUseNativeDialog)) {
        return false;
    }

    return strcmp(QFontDialog::staticMetaObject.className(), q->metaObject()->className()) == 0;
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 478, as _ZN18QFontDialogPrivate14updateFamiliesEv
inline void QFontDialogPrivate::updateFamilies()
{
    Q_Q(QFontDialog);

    enum match_t { MATCH_NONE = 0, MATCH_LAST_RESORT = 1, MATCH_APP = 2, MATCH_FAMILY = 3 };

    const QFontDialog::FontDialogOptions scalableMask = (QFontDialog::ScalableFonts | QFontDialog::NonScalableFonts);
    const QFontDialog::FontDialogOptions spacingMask = (QFontDialog::ProportionalFonts | QFontDialog::MonospacedFonts);
    const QFontDialog::FontDialogOptions options = q->options();

    QStringList familyNames;
    const auto families = QFontDatabase::families(writingSystem);
    for (const QString &family : families) {
        if (QFontDatabase::isPrivateFamily(family))
            continue;

        if ((options & scalableMask) && (options & scalableMask) != scalableMask) {
            if (bool(options & QFontDialog::ScalableFonts) != QFontDatabase::isSmoothlyScalable(family))
                continue;
        }
        if ((options & spacingMask) && (options & spacingMask) != spacingMask) {
            if (bool(options & QFontDialog::MonospacedFonts) != QFontDatabase::isFixedPitch(family))
                continue;
        }
        familyNames << family;
    }

    familyList->model()->setStringList(familyNames);

    QString foundryName1, familyName1, foundryName2, familyName2;
    int bestFamilyMatch = -1;
    match_t bestFamilyType = MATCH_NONE;

    QFont f;

    // ##### do the right thing for a list of family names in the font.
    QFontDatabasePrivate::parseFontName(family, foundryName1, familyName1);

    QStringList::const_iterator it = familyNames.constBegin();
    int i = 0;
    for(; it != familyNames.constEnd(); ++it, ++i) {
        QFontDatabasePrivate::parseFontName(*it, foundryName2, familyName2);

        //try to match...
        if (familyName1 == familyName2) {
            bestFamilyType = MATCH_FAMILY;
            if (foundryName1 == foundryName2) {
                bestFamilyMatch = i;
                break;
            }
            if (bestFamilyMatch < MATCH_FAMILY)
                bestFamilyMatch = i;
        }

        //and try some fall backs
        match_t type = MATCH_NONE;
        if (bestFamilyType <= MATCH_NONE && familyName2 == "helvetica"_L1)
            type = MATCH_LAST_RESORT;
        if (bestFamilyType <= MATCH_LAST_RESORT && familyName2 == f.family())
            type = MATCH_APP;
        // ### add fallback for writingSystem
        if (type != MATCH_NONE) {
            bestFamilyType = type;
            bestFamilyMatch = i;
        }
    }

    if (i != -1 && bestFamilyType != MATCH_NONE)
        familyList->setCurrentItem(bestFamilyMatch);
    else
        familyList->setCurrentItem(0);
    familyEdit->setText(familyList->currentText());
    if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
            && familyList->hasFocus())
        familyEdit->selectAll();

    updateStyles();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 561, as _ZN18QFontDialogPrivate12updateStylesEv
inline void QFontDialogPrivate::updateStyles()
{
    Q_Q(QFontDialog);
    QStringList styles = QFontDatabase::styles(familyList->currentText());
    styleList->model()->setStringList(styles);

    if (styles.isEmpty()) {
        styleEdit->clear();
        smoothScalable = false;
    } else {
        if (!style.isEmpty()) {
            bool found = false;
            bool first = true;
            QString cstyle = style;

        redo:
            for (int i = 0; i < static_cast<int>(styleList->count()); i++) {
                if (cstyle == styleList->text(i)) {
                     styleList->setCurrentItem(i);
                     found = true;
                     break;
                 }
            }
            if (!found && first) {
                if (cstyle.contains("Italic"_L1)) {
                    cstyle.replace("Italic"_L1, "Oblique"_L1);
                    first = false;
                    goto redo;
                } else if (cstyle.contains("Oblique"_L1)) {
                    cstyle.replace("Oblique"_L1, "Italic"_L1);
                    first = false;
                    goto redo;
                } else if (cstyle.contains("Regular"_L1)) {
                    cstyle.replace("Regular"_L1, "Normal"_L1);
                    first = false;
                    goto redo;
                } else if (cstyle.contains("Normal"_L1)) {
                    cstyle.replace("Normal"_L1, "Regular"_L1);
                    first = false;
                    goto redo;
                }
            }
            if (!found)
                styleList->setCurrentItem(0);
        } else {
            styleList->setCurrentItem(0);
        }

        styleEdit->setText(styleList->currentText());
        if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
                && styleList->hasFocus())
            styleEdit->selectAll();

        smoothScalable = QFontDatabase::isSmoothlyScalable(familyList->currentText(), styleList->currentText());
    }

    updateSizes();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 626, as _ZN18QFontDialogPrivate11updateSizesEv
inline void QFontDialogPrivate::updateSizes()
{
    Q_Q(QFontDialog);

    if (!familyList->currentText().isEmpty()) {
        QList<int> sizes = QFontDatabase::pointSizes(familyList->currentText(), styleList->currentText());

        int i = 0;
        int current = -1;
        QStringList str_sizes;
        str_sizes.reserve(sizes.size());
        for(QList<int>::const_iterator it = sizes.constBegin(); it != sizes.constEnd(); ++it) {
            str_sizes.append(QString::number(*it));
            if (current == -1 && *it == size)
                current = i;
            ++i;
        }
        sizeList->model()->setStringList(str_sizes);
        if (current != -1)
            sizeList->setCurrentItem(current);

        const QSignalBlocker blocker(sizeEdit);
        sizeEdit->setText((smoothScalable ? QString::number(size) : sizeList->currentText()));
        if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
                && sizeList->hasFocus())
            sizeEdit->selectAll();
    } else {
        sizeEdit->clear();
    }

    updateSample();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 659, as _ZN18QFontDialogPrivate12updateSampleEv
inline void QFontDialogPrivate::updateSample()
{
    // compute new font
    int pSize = sizeEdit->text().toInt();
    QFont newFont(QFontDatabase::font(familyList->currentText(), style, pSize));
    newFont.setStrikeOut(strikeout->isChecked());
    newFont.setUnderline(underline->isChecked());

    if (familyList->currentText().isEmpty())
        sampleEdit->clear();

    updateSampleFont(newFont);
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 76, as _ZN18QFontDialogPrivateC1Ev
inline QFontDialogPrivate::QFontDialogPrivate()
    : writingSystem(QFontDatabase::Any),
      options(QFontDialogOptions::create())
{
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 82, as _ZN18QFontDialogPrivateD1Ev
inline QFontDialogPrivate::~QFontDialogPrivate()
{
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 392, as _ZN18QFontDialogPrivate7getFontEPbRK5QFontP7QWidgetRK7QString6QFlagsIN11QFontDialog16FontDialogOptionEE
inline QFont QFontDialogPrivate::getFont(bool *ok, const QFont &initial, QWidget *parent,
                                  const QString &title, QFontDialog::FontDialogOptions options)
{
    QAutoPointer<QFontDialog> dlg(new QFontDialog(parent));
    dlg->setOptions(options);
    dlg->setCurrentFont(initial);
    if (!title.isEmpty())
        dlg->setWindowTitle(title);

    int ret = (dlg->exec() || (options & QFontDialog::NoButtons));
    if (ok)
        *ok = !!ret;
    if (ret && bool(dlg)) {
        return dlg->selectedFont();
    } else {
        return initial;
    }
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 685, as _ZN18QFontDialogPrivate24writingSystemHighlightedEi
inline void QFontDialogPrivate::writingSystemHighlighted(int index)
{
    writingSystem = QFontDatabase::WritingSystem(index);
    sampleEdit->setText(QFontDatabase::writingSystemSample(writingSystem));
    updateFamilies();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 673, as _ZN18QFontDialogPrivate16updateSampleFontERK5QFont
inline void QFontDialogPrivate::updateSampleFont(const QFont &newFont)
{
    Q_Q(QFontDialog);
    if (newFont != sampleEdit->font()) {
        sampleEdit->setFont(newFont);
        emit q->currentFontChanged(newFont);
    }
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 773, as _ZN18QFontDialogPrivate18retranslateStringsEv
inline void QFontDialogPrivate::retranslateStrings()
{
    familyAccel->setText(QFontDialog::tr("&Font"));
    styleAccel->setText(QFontDialog::tr("Font st&yle"));
    sizeAccel->setText(QFontDialog::tr("&Size"));
    effects->setTitle(QFontDialog::tr("Effects"));
    strikeout->setText(QFontDialog::tr("Stri&keout"));
    underline->setText(QFontDialog::tr("&Underline"));
    sample->setTitle(QFontDialog::tr("Sample"));
    writingSystemAccel->setText(QFontDialog::tr("Wr&iting System"));
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 750, as _ZN18QFontDialogPrivate11sizeChangedERK7QString
inline void QFontDialogPrivate::sizeChanged(const QString &s)
{
    // no need to check if the conversion is valid, since we have an QIntValidator in the size edit
    int size = s.toInt();
    if (this->size == size)
        return;

    this->size = size;
    if (sizeList->count() != 0) {
        int i;
        for (i = 0; i < sizeList->count() - 1; i++) {
            if (sizeList->text(i).toInt() >= this->size)
                break;
        }
        const QSignalBlocker blocker(sizeList);
        if (sizeList->text(i).toInt() == this->size)
            sizeList->setCurrentItem(i);
        else
            sizeList->clearSelection();
    }
    updateSample();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 695, as _ZN18QFontDialogPrivate17familyHighlightedEi
inline void QFontDialogPrivate::familyHighlighted(int i)
{
    Q_Q(QFontDialog);
    family = familyList->text(i);
    familyEdit->setText(family);
    if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
            && familyList->hasFocus())
        familyEdit->selectAll();

    updateStyles();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 712, as _ZN18QFontDialogPrivate16styleHighlightedEi
inline void QFontDialogPrivate::styleHighlighted(int index)
{
    Q_Q(QFontDialog);
    QString s = styleList->text(index);
    styleEdit->setText(s);
    if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
            && styleList->hasFocus())
        styleEdit->selectAll();

    style = s;

    updateSizes();
}

//  from src/widgets/dialogs/qfontdialog.cpp, line 731, as _ZN18QFontDialogPrivate15sizeHighlightedEi
inline void QFontDialogPrivate::sizeHighlighted(int index)
{
    Q_Q(QFontDialog);
    QString s = sizeList->text(index);
    sizeEdit->setText(s);
    if (q->style()->styleHint(QStyle::SH_FontDialog_SelectAssociatedText, nullptr, q)
            && sizeEdit->hasFocus())
        sizeEdit->selectAll();

    size = s.toInt();
    updateSample();
}
//  -----------------------------------------------------------------------

//  A QFontDialogPrivate that Python can take functions over in. Every QFontDialogPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
typedef bool (*CuteQFontDialogPrivateCall0)(const void *, int *);
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
typedef void (*CuteQFontDialogPrivateCall1)(const void *, bool, int *);
#endif  // QT_CONFIG(fontdialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
typedef void (*CuteQFontDialogPrivateCall2)(const void *, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
typedef void (*CuteQFontDialogPrivateCall3)(const void *, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFontDialogPrivateCall4)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef int (*CuteQFontDialogPrivateCall5)(const void *, int *);
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
typedef void (*CuteQFontDialogPrivateCall6)(const void *, int, QPlatformDialogHelper *, int *);
#endif  // QT_CONFIG(dialog)
typedef void (*CuteQFontDialogPrivateCall7)(const void *, int, int *);
typedef void (*CuteQFontDialogPrivateCall8)(const void *, int *);
typedef void * (*CuteQFontDialogPrivateCall9)(const void *, int *);
typedef const QPlatformBackingStoreRhiConfig * (*CuteQFontDialogPrivateCall10)(const void *, int *);
typedef const QWidgetPrivate::TextureData * (*CuteQFontDialogPrivateCall11)(const void *, int *);
typedef int (*CuteQFontDialogPrivateCall12)(const void *, int *);
typedef const QImage * (*CuteQFontDialogPrivateCall13)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall14)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall15)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall16)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall17)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall18)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall19)(const void *, int *);
typedef void (*CuteQFontDialogPrivateCall20)(const void *, int *);
typedef bool (*CuteQFontDialogPrivateCall21)(const void *, int *);
typedef bool (*CuteQFontDialogPrivateCall22)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQFontDialogPrivateCall23)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQFontDialogPrivate : public QFontDialogPrivate {
public:
  using QFontDialogPrivate::QFontDialogPrivate;
  void *taken[24] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
    if (!std::strcmp(key, "_ZNK14QDialogPrivate17canBeNativeDialogEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10setVisibleEb")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(fontdialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate10initHelperEP21QPlatformDialogHelper")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate8recreateEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZNK14QDialogPrivate10dialogCodeEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
#if QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QDialogPrivate10helperDoneEN7QDialog10DialogCodeEP21QPlatformDialogHelper")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(dialog)
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14setWindowFlagsE6QFlagsIN2Qt10WindowTypeEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14aboutToDestroyEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate11focusObjectEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate9rhiConfigEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWidgetPrivate7textureEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate16textureListFlagsEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15grabFramebufferEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25beginBackingStorePaintingEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate23endBackingStorePaintingEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate12beginComposeEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate10endComposeEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate29initializeViewportFramebufferEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate25resizeViewportFramebufferEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate14resolveSamplesEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate15isStereoEnabledEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWidgetPrivate24toggleStereoTargetBufferEv")) {
      taken[22] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
  //  bool QFontDialogPrivate::canBeNativeDialog() const
  bool canBeNativeDialog() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQFontDialogPrivateCall0 call = reinterpret_cast<CuteQFontDialogPrivateCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QFontDialogPrivate::canBeNativeDialog();
  }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(fontdialog)
  //  void QFontDialogPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[1]) {
      int handled = 0;
      CuteQFontDialogPrivateCall1 call = reinterpret_cast<CuteQFontDialogPrivateCall1>(taken[1]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QFontDialogPrivate::setVisible(visible);
  }
#endif  // QT_CONFIG(fontdialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
  //  void QFontDialogPrivate::initHelper(QPlatformDialogHelper *a0)
  void initHelper(QPlatformDialogHelper *a0) override {
    if (taken[2]) {
      int handled = 0;
      CuteQFontDialogPrivateCall2 call = reinterpret_cast<CuteQFontDialogPrivateCall2>(taken[2]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QFontDialogPrivate::initHelper(a0);
  }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
#if QT_CONFIG(fontdialog)
  //  void QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
  void helperPrepareShow(QPlatformDialogHelper *a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQFontDialogPrivateCall3 call = reinterpret_cast<CuteQFontDialogPrivateCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QFontDialogPrivate::helperPrepareShow(a0);
  }
#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::recreate()
  void recreate() override {
    if (taken[4]) {
      int handled = 0;
      CuteQFontDialogPrivateCall4 call = reinterpret_cast<CuteQFontDialogPrivateCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QDialogPrivate::recreate();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  int QDialogPrivate::dialogCode() const
  int dialogCode() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQFontDialogPrivateCall5 call = reinterpret_cast<CuteQFontDialogPrivateCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QDialogPrivate::dialogCode();
  }
#endif  // QT_CONFIG(dialog)

#if QT_CONFIG(dialog)
  //  void QDialogPrivate::helperDone(QDialog::DialogCode a0,
  //      QPlatformDialogHelper *a1)
  void helperDone(
      QDialog::DialogCode a0,
      QPlatformDialogHelper *a1) override {
    if (taken[6]) {
      int handled = 0;
      CuteQFontDialogPrivateCall6 call = reinterpret_cast<CuteQFontDialogPrivateCall6>(taken[6]);
      call(this, static_cast<int>(a0), a1, &handled);
      if (handled) return;
    }
    QDialogPrivate::helperDone(a0, a1);
  }
#endif  // QT_CONFIG(dialog)

  //  void QWidgetPrivate::setWindowFlags(Qt::WindowFlags windowFlags)
  void setWindowFlags(Qt::WindowFlags windowFlags) override {
    if (taken[7]) {
      int handled = 0;
      CuteQFontDialogPrivateCall7 call = reinterpret_cast<CuteQFontDialogPrivateCall7>(taken[7]);
      call(this, static_cast<int>(windowFlags.toInt()), &handled);
      if (handled) return;
    }
    QWidgetPrivate::setWindowFlags(windowFlags);
  }

  //  void QWidgetPrivate::aboutToDestroy()
  void aboutToDestroy() override {
    if (taken[8]) {
      int handled = 0;
      CuteQFontDialogPrivateCall8 call = reinterpret_cast<CuteQFontDialogPrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::aboutToDestroy();
  }

  //  QObject *QWidgetPrivate::focusObject()
  QObject *focusObject() override {
    if (taken[9]) {
      int handled = 0;
      CuteQFontDialogPrivateCall9 call = reinterpret_cast<CuteQFontDialogPrivateCall9>(taken[9]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QWidgetPrivate::focusObject();
  }

  //  QPlatformBackingStoreRhiConfig QWidgetPrivate::rhiConfig() const
  QPlatformBackingStoreRhiConfig rhiConfig() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQFontDialogPrivateCall10 call = reinterpret_cast<CuteQFontDialogPrivateCall10>(taken[10]);
      const QPlatformBackingStoreRhiConfig * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::rhiConfig();
  }

  //  TextureData QWidgetPrivate::texture() const
  QWidgetPrivate::TextureData texture() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQFontDialogPrivateCall11 call = reinterpret_cast<CuteQFontDialogPrivateCall11>(taken[11]);
      const QWidgetPrivate::TextureData * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::texture();
  }

  //  QPlatformTextureList::Flags QWidgetPrivate::textureListFlags()
  QPlatformTextureList::Flags textureListFlags() override {
    if (taken[12]) {
      int handled = 0;
      CuteQFontDialogPrivateCall12 call = reinterpret_cast<CuteQFontDialogPrivateCall12>(taken[12]);
      int given = call(this, &handled);
      if (handled) return QFlags<QPlatformTextureList::Flag>::fromInt(given);
    }
    return QWidgetPrivate::textureListFlags();
  }

  //  QImage QWidgetPrivate::grabFramebuffer()
  QImage grabFramebuffer() override {
    if (taken[13]) {
      int handled = 0;
      CuteQFontDialogPrivateCall13 call = reinterpret_cast<CuteQFontDialogPrivateCall13>(taken[13]);
      const QImage * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWidgetPrivate::grabFramebuffer();
  }

  //  void QWidgetPrivate::beginBackingStorePainting()
  void beginBackingStorePainting() override {
    if (taken[14]) {
      int handled = 0;
      CuteQFontDialogPrivateCall14 call = reinterpret_cast<CuteQFontDialogPrivateCall14>(taken[14]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::beginBackingStorePainting();
  }

  //  void QWidgetPrivate::endBackingStorePainting()
  void endBackingStorePainting() override {
    if (taken[15]) {
      int handled = 0;
      CuteQFontDialogPrivateCall15 call = reinterpret_cast<CuteQFontDialogPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::endBackingStorePainting();
  }

  //  void QWidgetPrivate::beginCompose()
  void beginCompose() override {
    if (taken[16]) {
      int handled = 0;
      CuteQFontDialogPrivateCall16 call = reinterpret_cast<CuteQFontDialogPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::beginCompose();
  }

  //  void QWidgetPrivate::endCompose()
  void endCompose() override {
    if (taken[17]) {
      int handled = 0;
      CuteQFontDialogPrivateCall17 call = reinterpret_cast<CuteQFontDialogPrivateCall17>(taken[17]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::endCompose();
  }

  //  void QWidgetPrivate::initializeViewportFramebuffer()
  void initializeViewportFramebuffer() override {
    if (taken[18]) {
      int handled = 0;
      CuteQFontDialogPrivateCall18 call = reinterpret_cast<CuteQFontDialogPrivateCall18>(taken[18]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::initializeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resizeViewportFramebuffer()
  void resizeViewportFramebuffer() override {
    if (taken[19]) {
      int handled = 0;
      CuteQFontDialogPrivateCall19 call = reinterpret_cast<CuteQFontDialogPrivateCall19>(taken[19]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::resizeViewportFramebuffer();
  }

  //  void QWidgetPrivate::resolveSamples()
  void resolveSamples() override {
    if (taken[20]) {
      int handled = 0;
      CuteQFontDialogPrivateCall20 call = reinterpret_cast<CuteQFontDialogPrivateCall20>(taken[20]);
      call(this, &handled);
      if (handled) return;
    }
    QWidgetPrivate::resolveSamples();
  }

  //  bool QWidgetPrivate::isStereoEnabled()
  bool isStereoEnabled() override {
    if (taken[21]) {
      int handled = 0;
      CuteQFontDialogPrivateCall21 call = reinterpret_cast<CuteQFontDialogPrivateCall21>(taken[21]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidgetPrivate::isStereoEnabled();
  }

  //  bool QWidgetPrivate::toggleStereoTargetBuffer()
  bool toggleStereoTargetBuffer() override {
    if (taken[22]) {
      int handled = 0;
      CuteQFontDialogPrivateCall22 call = reinterpret_cast<CuteQFontDialogPrivateCall22>(taken[22]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWidgetPrivate::toggleStereoTargetBuffer();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[23]) {
      int handled = 0;
      CuteQFontDialogPrivateCall23 call = reinterpret_cast<CuteQFontDialogPrivateCall23>(taken[23]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QFontDialog *QFontDialogPrivate::q_func()
extern "C" Q_DECL_EXPORT
QFontDialog *ritual_ZN18QFontDialogPrivate6q_funcEv(
    QFontDialogPrivate *self) {
  return self->q_func();
}

//  const QFontDialog *QFontDialogPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFontDialog *ritual_ZNK18QFontDialogPrivate6q_funcEv(
    const QFontDialogPrivate *self) {
  return self->q_func();
}

//  QFontDialogPrivate::QFontDialogPrivate()
extern "C" Q_DECL_EXPORT
QFontDialogPrivate *ritual_ZN18QFontDialogPrivateC1Ev() {
  return new CuteQFontDialogPrivate();
}

//  QFontDialogPrivate::~QFontDialogPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivateD1Ev(QFontDialogPrivate *self) {
  delete self;
}

//  QPlatformFontDialogHelper *QFontDialogPrivate::platformFontDialogHelper()
//      const
extern "C" Q_DECL_EXPORT
QPlatformFontDialogHelper *ritual_ZNK18QFontDialogPrivate24platformFontDialogHelperEv(
    const QFontDialogPrivate *self) {
  return self->platformFontDialogHelper();
}

//  QFont QFontDialogPrivate::getFont(bool *ok, const QFont &initial, QWidget
//      *parent, const QString &title, QFontDialog::FontDialogOptions
//      options)
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN18QFontDialogPrivate7getFontEPbRK5QFontP7QWidgetRK7QString6QFlagsIN11QFontDialog16FontDialogOptionEE(
    bool *ok,
    const QFont *initial,
    QWidget *parent,
    const QString *title,
    int options) {
  return new QFont(
      QFontDialogPrivate::getFont(
          ok,
          *initial,
          parent,
          *title,
          QFlags<QFontDialog::FontDialogOption>::fromInt(options)));
}

//  void QFontDialogPrivate::writingSystemHighlighted(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate24writingSystemHighlightedEi(
    QFontDialogPrivate *self,
    int a0) {
  self->writingSystemHighlighted(a0);
}

//  void QFontDialogPrivate::updateSampleFont(const QFont &newFont)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate16updateSampleFontERK5QFont(
    QFontDialogPrivate *self,
    const QFont *newFont) {
  self->updateSampleFont(*newFont);
}

//  void QFontDialogPrivate::retranslateStrings()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate18retranslateStringsEv(
    QFontDialogPrivate *self) {
  self->retranslateStrings();
}

//  bool QFontDialogPrivate::canBeNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QFontDialogPrivate17canBeNativeDialogEv(
    const QFontDialogPrivate *self) {
  return self->canBeNativeDialog();
}

//  void QFontDialogPrivate::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate10setVisibleEb(
    QFontDialogPrivate *self,
    bool visible) {
  self->setVisible(visible);
}

//  void QFontDialogPrivate::initHelper(QPlatformDialogHelper *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate10initHelperEP21QPlatformDialogHelper(
    QFontDialogPrivate *self,
    QPlatformDialogHelper *a0) {
  self->initHelper(a0);
}

//  void QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper(
    QFontDialogPrivate *self,
    QPlatformDialogHelper *a0) {
  self->helperPrepareShow(a0);
}

//  a Python function taken by a CuteQFontDialogPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontDialogPrivate(
    QFontDialogPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFontDialogPrivate *>(self)->take(key, call);
}

//  bool QFontDialogPrivate::canBeNativeDialog() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QFontDialogPrivate17canBeNativeDialogEv(
    const QFontDialogPrivate *self) {
  return self->QFontDialogPrivate::canBeNativeDialog();
}

//  void QFontDialogPrivate::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QFontDialogPrivate10setVisibleEb(
    QFontDialogPrivate *self,
    bool visible) {
  self->QFontDialogPrivate::setVisible(visible);
}

//  void QFontDialogPrivate::initHelper(QPlatformDialogHelper *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QFontDialogPrivate10initHelperEP21QPlatformDialogHelper(
    QFontDialogPrivate *self,
    QPlatformDialogHelper *a0) {
  self->QFontDialogPrivate::initHelper(a0);
}

//  void QFontDialogPrivate::helperPrepareShow(QPlatformDialogHelper *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QFontDialogPrivate17helperPrepareShowEP21QPlatformDialogHelper(
    QFontDialogPrivate *self,
    QPlatformDialogHelper *a0) {
  self->QFontDialogPrivate::helperPrepareShow(a0);
}

#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(fontdialog)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(fontdialog)
#if QT_CONFIG(fontdialog)
#include <QtCore/qbytearray.h>

//  reads the data member QLabel * QFontDialogPrivate::familyAccel
extern "C" Q_DECL_EXPORT
QLabel *ritual_get_18QFontDialogPrivate11familyAccel(
    QFontDialogPrivate *self) {
  return self->familyAccel;
}

//  writes the data member QLabel * QFontDialogPrivate::familyAccel
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate11familyAccel(
    QFontDialogPrivate *self,
    QLabel *value) {
  self->familyAccel = value;
}

//  reads the data member QLineEdit * QFontDialogPrivate::familyEdit
extern "C" Q_DECL_EXPORT
QLineEdit *ritual_get_18QFontDialogPrivate10familyEdit(
    QFontDialogPrivate *self) {
  return self->familyEdit;
}

//  writes the data member QLineEdit * QFontDialogPrivate::familyEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate10familyEdit(
    QFontDialogPrivate *self,
    QLineEdit *value) {
  self->familyEdit = value;
}

//  reads the data member QFontListView * QFontDialogPrivate::familyList
extern "C" Q_DECL_EXPORT
QFontListView *ritual_get_18QFontDialogPrivate10familyList(
    QFontDialogPrivate *self) {
  return self->familyList;
}

//  writes the data member QFontListView * QFontDialogPrivate::familyList
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate10familyList(
    QFontDialogPrivate *self,
    QFontListView *value) {
  self->familyList = value;
}

//  reads the data member QLabel * QFontDialogPrivate::styleAccel
extern "C" Q_DECL_EXPORT
QLabel *ritual_get_18QFontDialogPrivate10styleAccel(
    QFontDialogPrivate *self) {
  return self->styleAccel;
}

//  writes the data member QLabel * QFontDialogPrivate::styleAccel
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate10styleAccel(
    QFontDialogPrivate *self,
    QLabel *value) {
  self->styleAccel = value;
}

//  reads the data member QLineEdit * QFontDialogPrivate::styleEdit
extern "C" Q_DECL_EXPORT
QLineEdit *ritual_get_18QFontDialogPrivate9styleEdit(
    QFontDialogPrivate *self) {
  return self->styleEdit;
}

//  writes the data member QLineEdit * QFontDialogPrivate::styleEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9styleEdit(
    QFontDialogPrivate *self,
    QLineEdit *value) {
  self->styleEdit = value;
}

//  reads the data member QFontListView * QFontDialogPrivate::styleList
extern "C" Q_DECL_EXPORT
QFontListView *ritual_get_18QFontDialogPrivate9styleList(
    QFontDialogPrivate *self) {
  return self->styleList;
}

//  writes the data member QFontListView * QFontDialogPrivate::styleList
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9styleList(
    QFontDialogPrivate *self,
    QFontListView *value) {
  self->styleList = value;
}

//  reads the data member QLabel * QFontDialogPrivate::sizeAccel
extern "C" Q_DECL_EXPORT
QLabel *ritual_get_18QFontDialogPrivate9sizeAccel(QFontDialogPrivate *self) {
  return self->sizeAccel;
}

//  writes the data member QLabel * QFontDialogPrivate::sizeAccel
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9sizeAccel(
    QFontDialogPrivate *self,
    QLabel *value) {
  self->sizeAccel = value;
}

//  reads the data member QLineEdit * QFontDialogPrivate::sizeEdit
extern "C" Q_DECL_EXPORT
QLineEdit *ritual_get_18QFontDialogPrivate8sizeEdit(
    QFontDialogPrivate *self) {
  return self->sizeEdit;
}

//  writes the data member QLineEdit * QFontDialogPrivate::sizeEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate8sizeEdit(
    QFontDialogPrivate *self,
    QLineEdit *value) {
  self->sizeEdit = value;
}

//  reads the data member QFontListView * QFontDialogPrivate::sizeList
extern "C" Q_DECL_EXPORT
QFontListView *ritual_get_18QFontDialogPrivate8sizeList(
    QFontDialogPrivate *self) {
  return self->sizeList;
}

//  writes the data member QFontListView * QFontDialogPrivate::sizeList
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate8sizeList(
    QFontDialogPrivate *self,
    QFontListView *value) {
  self->sizeList = value;
}

//  reads the data member QGroupBox * QFontDialogPrivate::effects
extern "C" Q_DECL_EXPORT
QGroupBox *ritual_get_18QFontDialogPrivate7effects(
    QFontDialogPrivate *self) {
  return self->effects;
}

//  writes the data member QGroupBox * QFontDialogPrivate::effects
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate7effects(
    QFontDialogPrivate *self,
    QGroupBox *value) {
  self->effects = value;
}

//  reads the data member QCheckBox * QFontDialogPrivate::strikeout
extern "C" Q_DECL_EXPORT
QCheckBox *ritual_get_18QFontDialogPrivate9strikeout(
    QFontDialogPrivate *self) {
  return self->strikeout;
}

//  writes the data member QCheckBox * QFontDialogPrivate::strikeout
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9strikeout(
    QFontDialogPrivate *self,
    QCheckBox *value) {
  self->strikeout = value;
}

//  reads the data member QCheckBox * QFontDialogPrivate::underline
extern "C" Q_DECL_EXPORT
QCheckBox *ritual_get_18QFontDialogPrivate9underline(
    QFontDialogPrivate *self) {
  return self->underline;
}

//  writes the data member QCheckBox * QFontDialogPrivate::underline
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9underline(
    QFontDialogPrivate *self,
    QCheckBox *value) {
  self->underline = value;
}

//  reads the data member QComboBox * QFontDialogPrivate::color
extern "C" Q_DECL_EXPORT
QComboBox *ritual_get_18QFontDialogPrivate5color(QFontDialogPrivate *self) {
  return self->color;
}

//  writes the data member QComboBox * QFontDialogPrivate::color
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate5color(
    QFontDialogPrivate *self,
    QComboBox *value) {
  self->color = value;
}

//  reads the data member QGroupBox * QFontDialogPrivate::sample
extern "C" Q_DECL_EXPORT
QGroupBox *ritual_get_18QFontDialogPrivate6sample(QFontDialogPrivate *self) {
  return self->sample;
}

//  writes the data member QGroupBox * QFontDialogPrivate::sample
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate6sample(
    QFontDialogPrivate *self,
    QGroupBox *value) {
  self->sample = value;
}

//  reads the data member QLineEdit * QFontDialogPrivate::sampleEdit
extern "C" Q_DECL_EXPORT
QLineEdit *ritual_get_18QFontDialogPrivate10sampleEdit(
    QFontDialogPrivate *self) {
  return self->sampleEdit;
}

//  writes the data member QLineEdit * QFontDialogPrivate::sampleEdit
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate10sampleEdit(
    QFontDialogPrivate *self,
    QLineEdit *value) {
  self->sampleEdit = value;
}

//  reads the data member QLabel * QFontDialogPrivate::writingSystemAccel
extern "C" Q_DECL_EXPORT
QLabel *ritual_get_18QFontDialogPrivate18writingSystemAccel(
    QFontDialogPrivate *self) {
  return self->writingSystemAccel;
}

//  writes the data member QLabel * QFontDialogPrivate::writingSystemAccel
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate18writingSystemAccel(
    QFontDialogPrivate *self,
    QLabel *value) {
  self->writingSystemAccel = value;
}

//  reads the data member QComboBox * QFontDialogPrivate::writingSystemCombo
extern "C" Q_DECL_EXPORT
QComboBox *ritual_get_18QFontDialogPrivate18writingSystemCombo(
    QFontDialogPrivate *self) {
  return self->writingSystemCombo;
}

//  writes the data member QComboBox * QFontDialogPrivate::writingSystemCombo
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate18writingSystemCombo(
    QFontDialogPrivate *self,
    QComboBox *value) {
  self->writingSystemCombo = value;
}

//  reads the data member QBoxLayout * QFontDialogPrivate::buttonLayout
extern "C" Q_DECL_EXPORT
QBoxLayout *ritual_get_18QFontDialogPrivate12buttonLayout(
    QFontDialogPrivate *self) {
  return self->buttonLayout;
}

//  writes the data member QBoxLayout * QFontDialogPrivate::buttonLayout
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate12buttonLayout(
    QFontDialogPrivate *self,
    QBoxLayout *value) {
  self->buttonLayout = value;
}

//  reads the data member QBoxLayout * QFontDialogPrivate::effectsLayout
extern "C" Q_DECL_EXPORT
QBoxLayout *ritual_get_18QFontDialogPrivate13effectsLayout(
    QFontDialogPrivate *self) {
  return self->effectsLayout;
}

//  writes the data member QBoxLayout * QFontDialogPrivate::effectsLayout
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate13effectsLayout(
    QFontDialogPrivate *self,
    QBoxLayout *value) {
  self->effectsLayout = value;
}

//  reads the data member QBoxLayout * QFontDialogPrivate::sampleLayout
extern "C" Q_DECL_EXPORT
QBoxLayout *ritual_get_18QFontDialogPrivate12sampleLayout(
    QFontDialogPrivate *self) {
  return self->sampleLayout;
}

//  writes the data member QBoxLayout * QFontDialogPrivate::sampleLayout
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate12sampleLayout(
    QFontDialogPrivate *self,
    QBoxLayout *value) {
  self->sampleLayout = value;
}

//  reads the data member QBoxLayout * QFontDialogPrivate::sampleEditLayout
extern "C" Q_DECL_EXPORT
QBoxLayout *ritual_get_18QFontDialogPrivate16sampleEditLayout(
    QFontDialogPrivate *self) {
  return self->sampleEditLayout;
}

//  writes the data member QBoxLayout * QFontDialogPrivate::sampleEditLayout
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate16sampleEditLayout(
    QFontDialogPrivate *self,
    QBoxLayout *value) {
  self->sampleEditLayout = value;
}

//  reads the data member QDialogButtonBox * QFontDialogPrivate::buttonBox
extern "C" Q_DECL_EXPORT
QDialogButtonBox *ritual_get_18QFontDialogPrivate9buttonBox(
    QFontDialogPrivate *self) {
  return self->buttonBox;
}

//  writes the data member QDialogButtonBox * QFontDialogPrivate::buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate9buttonBox(
    QFontDialogPrivate *self,
    QDialogButtonBox *value) {
  self->buttonBox = value;
}

//  reads the data member QString QFontDialogPrivate::family
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QFontDialogPrivate6family(QFontDialogPrivate *self) {
  return new QString(self->family);
}

//  writes the data member QString QFontDialogPrivate::family
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate6family(
    QFontDialogPrivate *self,
    const QString *value) {
  self->family = *value;
}

//  reads the data member QFontDatabase::WritingSystem
//      QFontDialogPrivate::writingSystem
extern "C" Q_DECL_EXPORT
QFontDatabase::WritingSystem ritual_get_18QFontDialogPrivate13writingSystem(
    QFontDialogPrivate *self) {
  return self->writingSystem;
}

//  writes the data member QFontDatabase::WritingSystem
//      QFontDialogPrivate::writingSystem
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate13writingSystem(
    QFontDialogPrivate *self,
    QFontDatabase::WritingSystem value) {
  self->writingSystem = value;
}

//  reads the data member QString QFontDialogPrivate::style
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QFontDialogPrivate5style(QFontDialogPrivate *self) {
  return new QString(self->style);
}

//  writes the data member QString QFontDialogPrivate::style
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate5style(
    QFontDialogPrivate *self,
    const QString *value) {
  self->style = *value;
}

//  reads the data member int QFontDialogPrivate::size
extern "C" Q_DECL_EXPORT
int ritual_get_18QFontDialogPrivate4size(QFontDialogPrivate *self) {
  return self->size;
}

//  writes the data member int QFontDialogPrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate4size(
    QFontDialogPrivate *self,
    int value) {
  self->size = value;
}

//  reads the data member bool QFontDialogPrivate::smoothScalable
extern "C" Q_DECL_EXPORT
bool ritual_get_18QFontDialogPrivate14smoothScalable(
    QFontDialogPrivate *self) {
  return self->smoothScalable;
}

//  writes the data member bool QFontDialogPrivate::smoothScalable
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate14smoothScalable(
    QFontDialogPrivate *self,
    bool value) {
  self->smoothScalable = value;
}

//  reads the data member QFont QFontDialogPrivate::selectedFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QFontDialogPrivate12selectedFont(
    QFontDialogPrivate *self) {
  return &self->selectedFont;
}

//  writes the data member QFont QFontDialogPrivate::selectedFont
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate12selectedFont(
    QFontDialogPrivate *self,
    const QFont *value) {
  self->selectedFont = *value;
}

//  reads the data member QByteArray
//      QFontDialogPrivate::memberToDisconnectOnClose
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QFontDialogPrivate25memberToDisconnectOnClose(
    QFontDialogPrivate *self) {
  return &self->memberToDisconnectOnClose;
}

//  writes the data member QByteArray
//      QFontDialogPrivate::memberToDisconnectOnClose
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate25memberToDisconnectOnClose(
    QFontDialogPrivate *self,
    const QByteArray *value) {
  self->memberToDisconnectOnClose = *value;
}

//  reads the data member bool QFontDialogPrivate::optionsExplicitlySet
extern "C" Q_DECL_EXPORT
bool ritual_get_18QFontDialogPrivate20optionsExplicitlySet(
    QFontDialogPrivate *self) {
  return self->optionsExplicitlySet;
}

//  writes the data member bool QFontDialogPrivate::optionsExplicitlySet
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate20optionsExplicitlySet(
    QFontDialogPrivate *self,
    bool value) {
  self->optionsExplicitlySet = value;
}

#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(fontdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(fontdialog)
#if QT_CONFIG(fontdialog)

//  void QFontDialogPrivate::updateFamilies()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate14updateFamiliesEv(
    QFontDialogPrivate *self) {
  self->updateFamilies();
}

//  void QFontDialogPrivate::updateStyles()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate12updateStylesEv(
    QFontDialogPrivate *self) {
  self->updateStyles();
}

//  void QFontDialogPrivate::updateSizes()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate11updateSizesEv(QFontDialogPrivate *self) {
  self->updateSizes();
}

//  void QFontDialogPrivate::sizeChanged(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate11sizeChangedERK7QString(
    QFontDialogPrivate *self,
    const QString *a0) {
  self->sizeChanged(*a0);
}

//  void QFontDialogPrivate::familyHighlighted(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate17familyHighlightedEi(
    QFontDialogPrivate *self,
    int a0) {
  self->familyHighlighted(a0);
}

//  void QFontDialogPrivate::styleHighlighted(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate16styleHighlightedEi(
    QFontDialogPrivate *self,
    int a0) {
  self->styleHighlighted(a0);
}

//  void QFontDialogPrivate::sizeHighlighted(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate15sizeHighlightedEi(
    QFontDialogPrivate *self,
    int a0) {
  self->sizeHighlighted(a0);
}

//  void QFontDialogPrivate::updateSample()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QFontDialogPrivate12updateSampleEv(
    QFontDialogPrivate *self) {
  self->updateSample();
}

#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(fontdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qpa/qplatformdialoghelper.h>
#include <QtCore/qobject.h>

#if QT_CONFIG(fontdialog)
#if QT_CONFIG(fontdialog)

//  reads the data member QSharedPointer<QFontDialogOptions>
//      QFontDialogPrivate::options
extern "C" Q_DECL_EXPORT
QSharedPointer<QFontDialogOptions> *ritual_get_18QFontDialogPrivate7options(
    QFontDialogPrivate *self) {
  return new QSharedPointer<QFontDialogOptions>(self->options);
}

//  writes the data member QSharedPointer<QFontDialogOptions>
//      QFontDialogPrivate::options
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate7options(
    QFontDialogPrivate *self,
    const QSharedPointer<QFontDialogOptions> *value) {
  self->options = value ? *value : QSharedPointer<QFontDialogOptions>();
}

//  reads the data member QPointer<QObject>
//      QFontDialogPrivate::receiverToDisconnectOnClose
extern "C" Q_DECL_EXPORT
QObject *ritual_get_18QFontDialogPrivate27receiverToDisconnectOnClose(
    QFontDialogPrivate *self) {
  return (self->receiverToDisconnectOnClose).data();
}

//  writes the data member QPointer<QObject>
//      QFontDialogPrivate::receiverToDisconnectOnClose
extern "C" Q_DECL_EXPORT
void ritual_set_18QFontDialogPrivate27receiverToDisconnectOnClose(
    QFontDialogPrivate *self,
    QObject *value) {
  self->receiverToDisconnectOnClose = QPointer<QObject>(value);
}

//  a QSharedPointer<QFontDialogOptions> Python holds (get)
extern "C" Q_DECL_EXPORT
QFontDialogOptions *ritual_get_QFontDialogPrivate__qsp_QFontDialogOptions(
    QSharedPointer<QFontDialogOptions> *self) {
  return self->get();
}

//  a QSharedPointer<QFontDialogOptions> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QFontDialogOptions> *ritual_share_QFontDialogPrivate__qsp_QFontDialogOptions(
    QFontDialogOptions *self) {
  return new QSharedPointer<QFontDialogOptions>(self);
}

//  a QSharedPointer<QFontDialogOptions> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QFontDialogPrivate__qsp_QFontDialogOptions(
    QSharedPointer<QFontDialogOptions> *self) {
  delete self;
}

#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(fontdialog)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(fontdialog)
#if QT_CONFIG(fontdialog)

//  the QMetaType of QFontDialogPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontDialogPrivate() {
  return new QMetaType(QMetaType::fromType<QFontDialogPrivate>());
}

#endif  // QT_CONFIG(fontdialog)
#endif  // QT_CONFIG(fontdialog)
