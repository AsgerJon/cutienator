"""
TestQResourceBuilder asks each function of QResourceBuilder what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDir, QStringList, QVariant
from cutienator.QtDesigner import QResourceBuilder
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQResourceBuilder(CharonTest):
  """The functions of QResourceBuilder."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QResourceBuilder()
    self.other = QResourceBuilder()

  def test_theme_icon_names(self) -> None:
    """What 'themeIconNames' answers."""
    #  const QStringList &QResourceBuilder::themeIconNames()
    self.assertAnswer(
        QResourceBuilder.themeIconNames(),
        QStringList(
            [
                'AddressBookNew',
                'ApplicationExit',
                'AppointmentNew',
                'CallStart',
                'CallStop',
                'ContactNew',
                'DocumentNew',
                'DocumentOpen',
                'DocumentOpenRecent',
                'DocumentPageSetup',
                'DocumentPrint',
                'DocumentPrintPreview',
                'DocumentProperties',
                'DocumentRevert',
                'DocumentSave',
                'DocumentSaveAs',
                'DocumentSend',
                'EditClear',
                'EditCopy',
                'EditCut',
                'EditDelete',
                'EditFind',
                'EditPaste',
                'EditRedo',
                'EditSelectAll',
                'EditUndo',
                'FolderNew',
                'FormatIndentLess',
                'FormatIndentMore',
                'FormatJustifyCenter',
                'FormatJustifyFill',
                'FormatJustifyLeft',
                'FormatJustifyRight',
                'FormatTextDirectionLtr',
                'FormatTextDirectionRtl',
                'FormatTextBold',
                'FormatTextItalic',
                'FormatTextUnderline',
                'FormatTextStrikethrough',
                'GoDown',
                'GoHome',
                'GoNext',
                'GoPrevious',
                'GoUp',
                'HelpAbout',
                'HelpFaq',
                'InsertImage',
                'InsertLink',
                'InsertText',
                'ListAdd',
                'ListRemove',
                'MailForward',
                'MailMarkImportant',
                'MailMarkRead',
                'MailMarkUnread',
                'MailMessageNew',
                'MailReplyAll',
                'MailReplySender',
                'MailSend',
                'MediaEject',
                'MediaPlaybackPause',
                'MediaPlaybackStart',
                'MediaPlaybackStop',
                'MediaRecord',
                'MediaSeekBackward',
                'MediaSeekForward',
                'MediaSkipBackward',
                'MediaSkipForward',
                'ObjectRotateLeft',
                'ObjectRotateRight',
                'ProcessStop',
                'SystemLockScreen',
                'SystemLogOut',
                'SystemSearch',
                'SystemReboot',
                'SystemShutdown',
                'ToolsCheckSpelling',
                'ViewFullscreen',
                'ViewRefresh',
                'ViewRestore',
                'WindowClose',
                'WindowNew',
                'ZoomFitBest',
                'ZoomIn',
                'ZoomOut',
                'AudioCard',
                'AudioInputMicrophone',
                'Battery',
                'CameraPhoto',
                'CameraVideo',
                'CameraWeb',
                'Computer',
                'DriveHarddisk',
                'DriveOptical',
                'InputGaming',
                'InputKeyboard',
                'InputMouse',
                'InputTablet',
                'MediaFlash',
                'MediaOptical',
                'MediaTape',
                'MultimediaPlayer',
                'NetworkWired',
                'NetworkWireless',
                'Phone',
                'Printer',
                'Scanner',
                'VideoDisplay',
                'AppointmentMissed',
                'AppointmentSoon',
                'AudioVolumeHigh',
                'AudioVolumeLow',
                'AudioVolumeMedium',
                'AudioVolumeMuted',
                'BatteryCaution',
                'BatteryLow',
                'DialogError',
                'DialogInformation',
                'DialogPassword',
                'DialogQuestion',
                'DialogWarning',
                'FolderDragAccept',
                'FolderOpen',
                'FolderVisiting',
                'ImageLoading',
                'ImageMissing',
                'MailAttachment',
                'MailUnread',
                'MailRead',
                'MailReplied',
                'MediaPlaylistRepeat',
                'MediaPlaylistShuffle',
                'NetworkOffline',
                'PrinterPrinting',
                'SecurityHigh',
                'SecurityLow',
                'SoftwareUpdateAvailable',
                'SoftwareUpdateUrgent',
                'SyncError',
                'SyncSynchronizing',
                'UserAvailable',
                'UserOffline',
                'WeatherClear',
                'WeatherClearNight',
                'WeatherFewClouds',
                'WeatherFewCloudsNight',
                'WeatherFog',
                'WeatherShowers',
                'WeatherSnow',
                'WeatherStorm']))

  def test_theme_icon_index(self) -> None:
    """What 'themeIconIndex' answers."""
    #  int QResourceBuilder::themeIconIndex(QStringView name)
    self.assertAnswer(QResourceBuilder.themeIconIndex('Hello World'), -1)
    self.assertAnswer(QResourceBuilder.themeIconIndex('abcdefgh'), -1)

  def test_fully_qualified_theme_icon_name(self) -> None:
    """What 'fullyQualifiedThemeIconName' answers."""
    #  QString QResourceBuilder::fullyQualifiedThemeIconName(int i)
    self.assertAnswer(
        QResourceBuilder.fullyQualifiedThemeIconName(2),
        'QIcon::ThemeIcon::AppointmentNew')
    self.assertAnswer(
        QResourceBuilder.fullyQualifiedThemeIconName(3),
        'QIcon::ThemeIcon::CallStart')

  def test_to_native_value(self) -> None:
    """What 'toNativeValue' answers."""
    one, other = self.one, self.other
    #  QVariant QResourceBuilder::toNativeValue(const QVariant &value) const
    self.assertAnswer(one.toNativeValue(QVariant(5)), QVariant(5))
    self.assertAnswer(other.toNativeValue(QVariant('12')), QVariant('12'))

  def test_save_resource(self) -> None:
    """What 'saveResource' answers."""
    one, other = self.one, self.other
    #  DomProperty *QResourceBuilder::saveResource(const QDir
    #      &workingDirectory, const QVariant &value) const
    self.assertIsNone(one.saveResource(QDir('a/b'), QVariant(5)))
    self.assertIsNone(other.saveResource(QDir('c'), QVariant('12')))

  def test_is_resource_type(self) -> None:
    """What 'isResourceType' answers."""
    one, other = self.one, self.other
    #  bool QResourceBuilder::isResourceType(const QVariant &value) const
    self.assertAnswer(one.isResourceType(QVariant(5)), False)
    self.assertAnswer(other.isResourceType(QVariant('12')), False)
    self.assertAnswer(one.isResourceType(QVariant(2.5)), False)
    self.assertAnswer(other.isResourceType(QVariant(5)), False)

  def test_made(self) -> None:
    """What a new QResourceBuilder answers."""
    one, other = self.one, self.other
    #  QResourceBuilder::QResourceBuilder()
    made = QResourceBuilder()
    #  QResourceBuilder::QResourceBuilder(const QResourceBuilder &other)
    made = QResourceBuilder(other)
    made = QResourceBuilder(one)

class TestQResourceBuilderOfQt(TestQResourceBuilder):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
