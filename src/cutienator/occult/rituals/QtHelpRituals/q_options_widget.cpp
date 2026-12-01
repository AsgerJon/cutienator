//  Written by hand on 2026-11-25 from
//  QtHelp/6.12.0/QtHelp/private/qoptionswidget_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  Qt's library offers nothing of this class by name: only its
//  virtual functions are called, through the object.
//  Not written: the constructor and 'tr'; 'clear', which calls
//  'setOptions' that the library does not offer; 'validOptions',
//  'selectedOptions', 'setOptions' and the signal
//  'optionSelectionChanged', as they take or give a QStringList;
//  'setNoOptionText' and 'setInvalidOptionText', not inline.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtHelp/qhelp_global.h>
#include <QtTools/qttools-config.h>
#if QT_CONFIG(fullqthelp)
#include <QtHelp/6.12.0/QtHelp/private/qoptionswidget_p.h>

//  const QMetaObject *QOptionsWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QOptionsWidget10metaObjectEv(
    const QOptionsWidget *self) {
  return self->metaObject();
}

//  QOptionsWidget::~QOptionsWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidgetD1Ev(
    QOptionsWidget *self) {
  delete self;
}

#endif  // QT_CONFIG(fullqthelp)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if QT_CONFIG(fullqthelp)
#include <QtCore/qstring.h>
#include <QtWidgets/qlistwidget.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtHelp/private/qoptionswidget_p.h>
#include <QtWidgets/qitemdelegate.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qlistwidget.h>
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

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 15, as local:qoptionswidget.cpp:ListWidgetDelegate
class ListWidgetDelegate : public QItemDelegate
{
public:
    ListWidgetDelegate(QWidget *w) : QItemDelegate(w), m_widget(w) {}

    static bool isSeparator(const QModelIndex &index) {
        return index.data(Qt::AccessibleDescriptionRole).toString() == "separator"_L1;
    }
    static void setSeparator(QListWidgetItem *item) {
        item->setData(Qt::AccessibleDescriptionRole, QString::fromLatin1("separator"));
        item->setFlags(item->flags() & ~(Qt::ItemIsSelectable|Qt::ItemIsEnabled));
    }

protected:
    void paint(QPainter *painter, const QStyleOptionViewItem &option,
               const QModelIndex &index) const override
    {
        if (isSeparator(index)) {
            QRect rect = option.rect;
            if (const QAbstractItemView *view = qobject_cast<const QAbstractItemView*>(option.widget))
                rect.setWidth(view->viewport()->width());
            QStyleOption opt;
            opt.rect = rect;
            m_widget->style()->drawPrimitive(QStyle::PE_IndicatorToolBarSeparator, &opt, painter,
                                             m_widget);
        } else {
            QItemDelegate::paint(painter, option, index);
        }
    }

    QSize sizeHint(const QStyleOptionViewItem &option, const QModelIndex &index) const override
    {
        if (isSeparator(index)) {
            int pm = m_widget->style()->pixelMetric(QStyle::PM_DefaultFrameWidth, nullptr, m_widget);
            return {pm, pm};
        }
        return QItemDelegate::sizeHint(option, index);
    }

private:
    QWidget *m_widget;
};

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 58, as local:qoptionswidget.cpp:subtract
static QStringList subtract(const QStringList &minuend, const QStringList &subtrahend)
{
    QStringList result = minuend;
    for (const QString &str : subtrahend)
        result.removeOne(str);
    return result;
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 79, as _ZN14QOptionsWidget10setOptionsERK5QListI7QStringES4_
inline void QOptionsWidget::setOptions(const QStringList &validOptions, const QStringList &selectedOptions)
{
    m_listWidget->clear();
    m_optionToItem.clear();
    m_itemToOption.clear();

    m_validOptions = validOptions;
    m_validOptions.removeDuplicates();
    std::sort(m_validOptions.begin(), m_validOptions.end());

    m_selectedOptions = selectedOptions;
    m_selectedOptions.removeDuplicates();
    std::sort(m_selectedOptions.begin(), m_selectedOptions.end());

    m_invalidOptions = subtract(m_selectedOptions, m_validOptions);
    const QStringList validSelectedOptions = subtract(m_selectedOptions, m_invalidOptions);
    const QStringList validUnselectedOptions = subtract(m_validOptions, m_selectedOptions);

    for (const QString &option : validSelectedOptions)
        appendItem(option, true, true);

    for (const QString &option : std::as_const(m_invalidOptions))
        appendItem(option, false, true);

    if ((validSelectedOptions.size() + m_invalidOptions.size()) && validUnselectedOptions.size())
        appendSeparator();

    for (const QString &option : validUnselectedOptions) {
        appendItem(option, true, false);
        if (option.isEmpty() && validUnselectedOptions.size() > 1) // special No Option item
            appendSeparator();
    }
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 113, as _ZN14QOptionsWidget15setNoOptionTextERK7QString
inline void QOptionsWidget::setNoOptionText(const QString &text)
{
    if (m_noOptionText == text)
        return;

    m_noOptionText = text;

    // update GUI
    const auto itEnd = m_optionToItem.constEnd();
    for (auto it = m_optionToItem.constBegin(); it != itEnd; ++it) {
        const QString optionName = it.key();
        if (optionName.isEmpty())
            it.value()->setText(optionText(optionName, m_validOptions.contains(optionName)));
    }
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 129, as _ZN14QOptionsWidget20setInvalidOptionTextERK7QString
inline void QOptionsWidget::setInvalidOptionText(const QString &text)
{
    if (m_invalidOptionText == text)
        return;

    m_invalidOptionText = text;

    // update GUI
    for (const QString &option : std::as_const(m_invalidOptions))
        m_optionToItem.value(option)->setText(optionText(option, false));
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 141, as _ZNK14QOptionsWidget10optionTextERK7QStringb
inline QString QOptionsWidget::optionText(const QString &optionName, bool valid) const
{
    QString text = optionName;
    if (optionName.isEmpty())
        text = u'[' + m_noOptionText + u']';
    if (!valid)
        text += "\t["_L1 + m_invalidOptionText + u']';
    return text;
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 151, as _ZN14QOptionsWidget10appendItemERK7QStringbb
inline QListWidgetItem *QOptionsWidget::appendItem(const QString &optionName, bool valid, bool selected)
{
    QListWidgetItem *optionItem = new QListWidgetItem(optionText(optionName, valid), m_listWidget);
    optionItem->setCheckState(selected ? Qt::Checked : Qt::Unchecked);
    m_listWidget->addItem(optionItem);
    m_optionToItem[optionName] = optionItem;
    m_itemToOption[optionItem] = optionName;
    return optionItem;
}

//  from ../qttools/src/assistant/help/qoptionswidget.cpp, line 161, as _ZN14QOptionsWidget15appendSeparatorEv
inline void QOptionsWidget::appendSeparator()
{
    QListWidgetItem *separatorItem = new QListWidgetItem(m_listWidget);
    ListWidgetDelegate::setSeparator(separatorItem);
    m_listWidget->addItem(separatorItem);
}

//  -----------------------------------------------------------------------

//  void QOptionsWidget::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget5clearEv(QOptionsWidget *self) {
  self->clear();
}

//  void QOptionsWidget::setOptions(const QStringList &validOptions, const
//      QStringList &selectedOptions)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget10setOptionsERK5QListI7QStringES4_(
    QOptionsWidget *self,
    const QList<QString> *validOptions,
    const QList<QString> *selectedOptions) {
  self->setOptions(*validOptions, *selectedOptions);
}

//  QStringList QOptionsWidget::validOptions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK14QOptionsWidget12validOptionsEv(
    const QOptionsWidget *self) {
  return new QList<QString>(self->validOptions());
}

//  QStringList QOptionsWidget::selectedOptions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK14QOptionsWidget15selectedOptionsEv(
    const QOptionsWidget *self) {
  return new QList<QString>(self->selectedOptions());
}

//  void QOptionsWidget::setNoOptionText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget15setNoOptionTextERK7QString(
    QOptionsWidget *self,
    const QString *text) {
  self->setNoOptionText(*text);
}

//  void QOptionsWidget::setInvalidOptionText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget20setInvalidOptionTextERK7QString(
    QOptionsWidget *self,
    const QString *text) {
  self->setInvalidOptionText(*text);
}

//  void QOptionsWidget::optionSelectionChanged(const QStringList &options)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget22optionSelectionChangedERK5QListI7QStringE(
    QOptionsWidget *self,
    const QList<QString> *options) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QOptionsWidget")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "optionSelectionChanged(const QStringList &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "optionSelectionChanged(const QStringList &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(options)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QString QOptionsWidget::optionText(const QString &optionName, bool valid)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QOptionsWidget10optionTextERK7QStringb(
    const QOptionsWidget *self,
    const QString *optionName,
    bool valid) {
  return new QString(self->optionText(*optionName, valid));
}

//  QListWidgetItem *QOptionsWidget::appendItem(const QString &optionName,
//      bool valid, bool selected)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN14QOptionsWidget10appendItemERK7QStringbb(
    QOptionsWidget *self,
    const QString *optionName,
    bool valid,
    bool selected) {
  return self->appendItem(*optionName, valid, selected);
}

//  void QOptionsWidget::appendSeparator()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QOptionsWidget15appendSeparatorEv(QOptionsWidget *self) {
  self->appendSeparator();
}

//  reads the data member QListWidget * QOptionsWidget::m_listWidget
extern "C" Q_DECL_EXPORT
QListWidget *ritual_get_14QOptionsWidget12m_listWidget(
    QOptionsWidget *self) {
  return self->m_listWidget;
}

//  writes the data member QListWidget * QOptionsWidget::m_listWidget
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget12m_listWidget(
    QOptionsWidget *self,
    QListWidget *value) {
  self->m_listWidget = value;
}

//  reads the data member QString QOptionsWidget::m_noOptionText
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOptionsWidget14m_noOptionText(QOptionsWidget *self) {
  return new QString(self->m_noOptionText);
}

//  writes the data member QString QOptionsWidget::m_noOptionText
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget14m_noOptionText(
    QOptionsWidget *self,
    const QString *value) {
  self->m_noOptionText = *value;
}

//  reads the data member QString QOptionsWidget::m_invalidOptionText
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QOptionsWidget19m_invalidOptionText(
    QOptionsWidget *self) {
  return new QString(self->m_invalidOptionText);
}

//  writes the data member QString QOptionsWidget::m_invalidOptionText
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget19m_invalidOptionText(
    QOptionsWidget *self,
    const QString *value) {
  self->m_invalidOptionText = *value;
}

//  reads the data member QStringList QOptionsWidget::m_validOptions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QOptionsWidget14m_validOptions(
    QOptionsWidget *self) {
  return &self->m_validOptions;
}

//  writes the data member QStringList QOptionsWidget::m_validOptions
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget14m_validOptions(
    QOptionsWidget *self,
    const QList<QString> *value) {
  self->m_validOptions = *value;
}

//  reads the data member QStringList QOptionsWidget::m_invalidOptions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QOptionsWidget16m_invalidOptions(
    QOptionsWidget *self) {
  return &self->m_invalidOptions;
}

//  writes the data member QStringList QOptionsWidget::m_invalidOptions
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget16m_invalidOptions(
    QOptionsWidget *self,
    const QList<QString> *value) {
  self->m_invalidOptions = *value;
}

//  reads the data member QStringList QOptionsWidget::m_selectedOptions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QOptionsWidget17m_selectedOptions(
    QOptionsWidget *self) {
  return &self->m_selectedOptions;
}

//  writes the data member QStringList QOptionsWidget::m_selectedOptions
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget17m_selectedOptions(
    QOptionsWidget *self,
    const QList<QString> *value) {
  self->m_selectedOptions = *value;
}

//  reads the data member QHash<QString, QListWidgetItem *>
//      QOptionsWidget::m_optionToItem
extern "C" Q_DECL_EXPORT
QHash<QString, QListWidgetItem *> *ritual_get_14QOptionsWidget14m_optionToItem(
    QOptionsWidget *self) {
  return &self->m_optionToItem;
}

//  writes the data member QHash<QString, QListWidgetItem *>
//      QOptionsWidget::m_optionToItem
extern "C" Q_DECL_EXPORT
void ritual_set_14QOptionsWidget14m_optionToItem(
    QOptionsWidget *self,
    const QHash<QString, QListWidgetItem *> *value) {
  self->m_optionToItem = *value;
}

#endif  // QT_CONFIG(fullqthelp)
